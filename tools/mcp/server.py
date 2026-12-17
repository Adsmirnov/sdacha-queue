#!/usr/bin/env python3
"""MCP-сервер проекта «Очередь на сдачу»: один адрес для вопроса.

Ресурсы — документы с идентификатором и версией: действующий регламент, спеки OpenSpec,
контракт OpenAPI, AGENTS.md и навык проекта.
Инструменты — действия: поиск по регламенту (тот же BM25, что у поддержки), пункты
регламента, процитированные в тексте issue, и трассировка check_refs.

Своего сервер не считает ничего: он выставляет наружу то, что уже есть в репозитории.
Только стандартная библиотека; работает офлайн, без ключей.

Транспорт — stdio: по одному сообщению JSON-RPC 2.0 в строке.

    python3 tools/mcp/server.py       # сервер: читает stdin, пишет stdout
    python3 tools/mcp/selftest.py     # один прогон без MCP-клиента
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools" / "support"))
sys.path.insert(0, str(ROOT / "tools" / "ai"))
from tools.reglament import active_path  # noqa: E402

PROTOCOL_VERSION = "2025-06-18"
SPECS_DIR = ROOT / "openspec" / "specs"
CONTRACT = ROOT / "api" / "openapi.yaml"
AGENTS = ROOT / "AGENTS.md"
SKILL = ROOT / ".skills" / "rule-change" / "SKILL.md"


def contract_version() -> str:
    m = re.search(r"^  version:\s*(\S+)", CONTRACT.read_text(encoding="utf-8"), re.M)
    return m.group(1) if m else "—"


def active_reglament() -> Path:
    """Действующая редакция — общий поиск в tools/reglament.py."""
    return active_path()


def _key_error(e: KeyError) -> str:
    """Текст KeyError без кавычек: str(KeyError("x")) даёт «'x'»."""
    return str(e.args[0]) if e.args else "неизвестный ресурс"


def resources() -> list[dict]:
    reg = active_reglament()
    out = [{
        "uri": f"reglament://{reg.stem}",
        "name": f"Регламент {reg.stem} (действующая редакция)",
        "description": "Норма курса: пункты §N.M, на которые ссылаются спеки и контракт",
        "mimeType": "text/markdown",
    }]
    for spec in sorted(SPECS_DIR.glob("*/spec.md")):
        out.append({
            "uri": f"spec://{spec.parent.name}",
            "name": f"Спецификация OpenSpec «{spec.parent.name}»",
            "description": "Требования и сценарии «Дано / Когда / Тогда»",
            "mimeType": "text/markdown",
        })
    out.append({
        "uri": "contract://openapi",
        "name": f"Контракт OpenAPI {contract_version()}",
        "description": "api/openapi.yaml — единственный источник формы запросов и ответов",
        "mimeType": "application/yaml",
    })
    if AGENTS.exists():
        out.append({
            "uri": "agents://AGENTS.md",
            "name": "Правила репозитория для агентов",
            "description": "Источники правды, правила изменения, проверки",
            "mimeType": "text/markdown",
        })
    if SKILL.exists():
        out.append({
            "uri": "skill://rule-change",
            "name": "Навык проекта rule-change",
            "description": "Как менять правило записи или отмены: вход, что менять, проверки",
            "mimeType": "text/markdown",
        })
    return out


def read_resource(uri: str) -> tuple[str, str]:
    """(текст, mimeType) по URI ресурса."""
    scheme, _, rest = uri.partition("://")
    if scheme == "reglament":
        reg = active_reglament()
        if rest != reg.stem:
            raise KeyError(f"неизвестная редакция: {uri} (действующая — {reg.stem})")
        return reg.read_text(encoding="utf-8"), "text/markdown"
    if scheme == "spec":
        p = SPECS_DIR / rest / "spec.md"
        if not p.exists():
            raise KeyError(f"нет спецификации: {uri}")
        return p.read_text(encoding="utf-8"), "text/markdown"
    if uri == "contract://openapi":
        return CONTRACT.read_text(encoding="utf-8"), "application/yaml"
    if uri == "agents://AGENTS.md" and AGENTS.exists():
        return AGENTS.read_text(encoding="utf-8"), "text/markdown"
    if uri == "skill://rule-change" and SKILL.exists():
        return SKILL.read_text(encoding="utf-8"), "text/markdown"
    raise KeyError(f"неизвестный ресурс: {uri}")


TOOLS = [
    {
        "name": "search_reglament",
        "description": "Найти пункты регламента и статьи справки по вопросу: тот же BM25, "
                       "что у поддержки, с фильтром применимости редакций.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Вопрос словами"},
                "k": {"type": "integer", "description": "Сколько фрагментов вернуть (по умолчанию 3)"},
            },
            "required": ["query"],
        },
    },
    {
        "name": "task_context",
        "description": "Пункты регламента, на которые ссылается текст issue: только "
                       "процитированные, а не весь регламент.",
        "inputSchema": {
            "type": "object",
            "properties": {"issue_text": {"type": "string", "description": "Текст issue целиком"}},
            "required": ["issue_text"],
        },
    },
    {
        "name": "check_refs",
        "description": "Трассировка регламент → спеки → контракт: запускает tools/check_refs.py.",
        "inputSchema": {"type": "object", "properties": {}},
    },
]


def call_tool(name: str, args: dict) -> str:
    if name == "search_reglament":
        from retrieve import Retriever  # tools/support/retrieve.py

        query = str(args.get("query", "")).strip()
        if not query:
            return "Пустой вопрос: передайте текст вопроса."
        result = Retriever().search(query, k=int(args.get("k", 3)))
        if result.refused or not result.hits:
            return ("Источника нет: в регламенте и справке ответа не нашлось, "
                    "вопрос передают преподавателю.")
        return "\n\n".join(f"[{h.chunk.cid}] {h.chunk.meta}\n{h.chunk.text}" for h in result.hits)

    if name == "task_context":
        import context as ai_context  # tools/ai/context.py

        text = str(args.get("issue_text", ""))
        points = ai_context.cited_points(text)
        if not points:
            return "В тексте нет ссылок вида §N.M или D-NN: укажите пункт регламента."
        return ai_context.reg_excerpt(points)

    if name == "check_refs":
        proc = subprocess.run([sys.executable, str(ROOT / "tools" / "check_refs.py")],
                              cwd=ROOT, capture_output=True, text=True, check=False)
        return (proc.stdout + proc.stderr).strip() or f"код возврата {proc.returncode}"

    raise KeyError(f"неизвестный инструмент: {name}")


def ok(mid, result) -> dict:
    return {"jsonrpc": "2.0", "id": mid, "result": result}


def fail(mid, code: int, message: str) -> dict:
    return {"jsonrpc": "2.0", "id": mid, "error": {"code": code, "message": message}}


def handle(msg: dict) -> dict | None:
    """Ответ на одно сообщение JSON-RPC; для уведомлений — None."""
    method = msg.get("method")
    mid = msg.get("id")
    params = msg.get("params") or {}

    if msg.get("jsonrpc") != "2.0":
        return fail(mid, -32600, "ожидается JSON-RPC 2.0")

    if method == "initialize":
        return ok(mid, {
            "protocolVersion": params.get("protocolVersion") or PROTOCOL_VERSION,
            "capabilities": {"resources": {"listChanged": False}, "tools": {"listChanged": False}},
            "serverInfo": {"name": "sdacha-queue", "version": contract_version()},
        })
    if method in ("notifications/initialized", "initialized"):
        return None
    if method == "ping":
        return ok(mid, {})
    if method == "resources/list":
        return ok(mid, {"resources": resources()})
    if method == "resources/read":
        uri = params.get("uri", "")
        try:
            text, mime = read_resource(uri)
        except KeyError as e:
            return fail(mid, -32602, _key_error(e))
        return ok(mid, {"contents": [{"uri": uri, "mimeType": mime, "text": text}]})
    if method == "tools/list":
        return ok(mid, {"tools": TOOLS})
    if method == "tools/call":
        try:
            text = call_tool(params.get("name", ""), params.get("arguments") or {})
        except KeyError as e:
            return fail(mid, -32602, _key_error(e))
        except Exception as e:  # ошибка инструмента — это ответ инструмента, а не сбой сервера
            return ok(mid, {"content": [{"type": "text", "text": f"Ошибка инструмента: {e}"}],
                            "isError": True})
        return ok(mid, {"content": [{"type": "text", "text": text}], "isError": False})
    if mid is None:  # неизвестное уведомление — молча пропускаем
        return None
    return fail(mid, -32601, f"неизвестный метод: {method}")


def write(msg: dict) -> None:
    sys.stdout.write(json.dumps(msg, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def main() -> int:
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError as e:
            write(fail(None, -32700, f"не JSON: {e}"))
            continue
        if not isinstance(msg, dict):
            write(fail(None, -32600, "ожидается объект JSON-RPC 2.0, а не список или значение"))
            continue
        resp = handle(msg)
        if resp is not None:
            write(resp)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
