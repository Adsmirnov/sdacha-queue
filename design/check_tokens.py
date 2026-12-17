#!/usr/bin/env python3
"""Сверка зеркала токенов: design/tokens.css ↔ design/tokens.json.

Источник значений — tokens.css (так написано в его шапке). tokens.json — зеркало
в формате Design Tokens Community Group; руками его не правят. Скрипт проверяет,
что зеркало не разъехалось: одно и то же имя и одно и то же значение с обеих сторон,
ссылки var(--x) разрешаются до значения.

    python3 design/check_tokens.py      # код возврата 1, если есть расхождения
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CSS = HERE / "tokens.css"
JSON_FILE = HERE / "tokens.json"

COMMENT = re.compile(r"/\*.*?\*/", re.S)
DECL = re.compile(r"--([a-z0-9-]+)\s*:\s*([^;]+);")
VAR = re.compile(r"var\(--([a-z0-9-]+)\)")


def css_tokens() -> dict[str, str]:
    """Канонические значения — только из первого блока :root.

    Позже в файле бывают @media-переопределения (prefers-reduced-motion обнуляет motion);
    в зеркало они не входят и сравнивать надо с исходными значениями.
    """
    text = COMMENT.sub("", CSS.read_text(encoding="utf-8"))
    start = text.index(":root {") + len(":root {")
    body = text[start:text.index("}", start)]
    return {m.group(1): " ".join(m.group(2).split()) for m in DECL.finditer(body)}


def resolve(name: str, raw: dict[str, str], seen: tuple[str, ...] = ()) -> str:
    """var(--x) → значение --x; цепочки разрешаются, кольцо — ошибка."""
    if name in seen:
        raise ValueError(f"циклическая ссылка: {' → '.join(seen + (name,))}")
    value = raw[name]
    m = VAR.fullmatch(value)
    if m is None:
        return value
    return resolve(m.group(1), raw, seen + (name,))


def json_tokens(node: object, out: dict[str, str]) -> dict[str, str]:
    if isinstance(node, dict):
        for key, value in node.items():
            if key.startswith("$"):
                continue
            if isinstance(value, dict) and "$value" in value:
                out[key] = " ".join(str(value["$value"]).split())
            else:
                json_tokens(value, out)
    return out


def main() -> int:
    raw = css_tokens()
    mirror = json_tokens(json.loads(JSON_FILE.read_text(encoding="utf-8")), {})
    errors: list[str] = []

    for name in sorted(raw):
        want = resolve(name, raw)
        got = mirror.get(name)
        if got is None:
            errors.append(f"`--{name}` есть в tokens.css, нет в tokens.json")
        elif got != want:
            errors.append(f"`--{name}`: в tokens.css {want!r}, в tokens.json {got!r}")
    for name in sorted(set(mirror) - set(raw)):
        errors.append(f"`{name}` есть в tokens.json, нет в tokens.css")

    for line in errors:
        print(f"- ❌ {line}")
    if not errors:
        print(f"✅ tokens.json повторяет tokens.css: {len(raw)} переменных, расхождений нет")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
