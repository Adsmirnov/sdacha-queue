"""Тесты инструментов из tools/: трассировка, документация, поиск, валидатор ответа модели, MCP.

Репозиторий учит «сначала тест» — значит и сами инструменты проверяются тем же pytest,
а не глазами. Запуск: (cd backend && uv run pytest -q tests/test_tools.py).
"""

from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.ai import llm_step  # noqa: E402
from tools.support.retrieve import Retriever  # noqa: E402


def run(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run([sys.executable, *args], cwd=ROOT, capture_output=True, text=True, check=False)


# ---- регламент, трассировка и документация -------------------------------------------------


def test_reglament__действующая_редакция_по_метаданным():
    from tools.reglament import active_text

    name, text = active_text()
    assert name == "REG-QUEUE-2"  # не REG-QUEUE-3: он черновик
    assert "status: active" in text


def test_check_refs__репозиторий_чист():
    proc = run(str(ROOT / "tools" / "check_refs.py"))
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "ошибок трассировки 0" in proc.stdout


def test_docs_check__репозиторий_чист(tmp_path):
    out = tmp_path / "docs_check.md"
    proc = run(str(ROOT / "tools" / "ai" / "docs_check.py"), "--out", str(out))
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "Расхождений не найдено" in out.read_text(encoding="utf-8")


# ---- поиск по регламенту --------------------------------------------------------------------


def test_retrieve__находит_пункт_про_порог():
    result = Retriever().search("сколько часов до начала записи", k=3)
    assert not result.refused
    assert result.hits[0].chunk.cid == "REG-QUEUE-2 §3.4"


def test_retrieve__без_источника_отказывает():
    result = Retriever().search("какая погода на Марсе", k=3)
    assert result.refused


# ---- валидатор ответа модели ----------------------------------------------------------------

SCHEMA = {
    "type": "object",
    "properties": {
        "verdict": {"type": "string", "enum": ["ok", "changes_requested"]},
        "n": {"type": "integer"},
    },
    "required": ["verdict"],
    "additionalProperties": False,
}


def test_validate__валидный_ответ():
    assert llm_step.validate({"verdict": "ok", "n": 1}, SCHEMA) == []


def test_validate__лишнее_поле_и_значение_не_из_enum():
    errors = llm_step.validate({"verdict": "maybe", "лишнее": 1}, SCHEMA)
    assert any("лишнее" in e for e in errors)
    assert any("не из" in e for e in errors)


def test_validate__bool_не_считается_числом():
    errors = llm_step.validate({"verdict": "ok", "n": True}, SCHEMA)
    assert any("integer" in e for e in errors)


def test_validate__незнакомое_ключевое_слово_это_ошибка():
    with pytest.raises(ValueError, match="pattern"):
        llm_step.validate("abc", {"type": "string", "pattern": "^a"})


def test_drop_unsupported__цитата_из_контекста_остаётся():
    ctx = "+       me = self._user(c, user_id)\n-        старое\n"
    d = {
        "verdict": "changes_requested",
        "findings": [{"evidence": "me = self._user(c, user_id)"}],
        "summary": "",
    }
    out, dropped = llm_step.drop_unsupported(d, "review", ctx)
    assert dropped == 0
    assert len(out["findings"]) == 1
    assert out["verdict"] == "changes_requested"


def test_drop_unsupported__придуманная_цитата_отбрасывается_и_вердикт_needs_human():
    d = {
        "verdict": "changes_requested",
        "findings": [{"evidence": "такого текста в контексте нет"}],
        "summary": "",
    }
    out, dropped = llm_step.drop_unsupported(d, "review", "контекст без этой цитаты")
    assert dropped == 1
    assert out["findings"] == []
    assert out["verdict"] == "needs_human"


# ---- MCP-сервер -----------------------------------------------------------------------------


def _mcp_server():
    spec = importlib.util.spec_from_file_location("sdacha_mcp_server", ROOT / "tools" / "mcp" / "server.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_mcp__ping_и_список_ресурсов():
    server = _mcp_server()
    assert server.handle({"jsonrpc": "2.0", "id": 1, "method": "ping"})["result"] == {}
    listed = server.handle({"jsonrpc": "2.0", "id": 2, "method": "resources/list"})
    uris = {r["uri"] for r in listed["result"]["resources"]}
    assert {"contract://openapi", "reglament://REG-QUEUE-2", "skill://rule-change"} <= uris


def test_mcp__черновик_регламента_и_чужая_версия_протокола_отклоняются():
    server = _mcp_server()
    bad_uri = server.handle(
        {"jsonrpc": "2.0", "id": 3, "method": "resources/read", "params": {"uri": "reglament://REG-QUEUE-3"}}
    )
    assert bad_uri["error"]["code"] == -32602
    assert bad_uri["error"]["message"].startswith("неизвестная редакция")
    assert "'" not in bad_uri["error"]["message"]  # текст KeyError без кавычек
    bad_version = server.handle({"jsonrpc": "1.0", "id": 4, "method": "ping"})
    assert bad_version["error"]["code"] == -32600


def test_mcp__сервер_переживает_массив_вместо_объекта():
    proc = subprocess.run(
        [sys.executable, str(ROOT / "tools" / "mcp" / "server.py")],
        input="[]\n",
        capture_output=True,
        text=True,
        check=False,
        cwd=ROOT,
    )
    assert proc.returncode == 0, proc.stderr
    answer = json.loads(proc.stdout.splitlines()[0])
    assert answer["error"]["code"] == -32600
