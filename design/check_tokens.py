#!/usr/bin/env python3
"""Check the token mirror: design/tokens.css ↔ design/tokens.json.

The source of values is tokens.css (as its header says). tokens.json is a mirror in the
Design Tokens Community Group format; it is never edited by hand. The script checks that the
mirror has not drifted: the same names and the same values on both sides, with var(--x)
references resolved to their values.

    python3 design/check_tokens.py      # exit code 1 if there are divergences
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
    """Canonical values come from the first :root block only.

    Later in the file there may be @media overrides (prefers-reduced-motion zeroes motion);
    they are not part of the mirror and the comparison must be against the original values.
    """
    text = COMMENT.sub("", CSS.read_text(encoding="utf-8"))
    start = text.index(":root {") + len(":root {")
    body = text[start:text.index("}", start)]
    return {m.group(1): " ".join(m.group(2).split()) for m in DECL.finditer(body)}


def resolve(name: str, raw: dict[str, str], seen: tuple[str, ...] = ()) -> str:
    if name in seen:
        raise ValueError(f"circular reference: {' → '.join(seen + (name,))}")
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
            errors.append(f"`--{name}` is in tokens.css, missing from tokens.json")
        elif got != want:
            errors.append(f"`--{name}`: tokens.css has {want!r}, tokens.json has {got!r}")
    for name in sorted(set(mirror) - set(raw)):
        errors.append(f"`{name}` is in tokens.json, missing from tokens.css")

    for line in errors:
        print(f"- ❌ {line}")
    if not errors:
        print(f"✅ tokens.json mirrors tokens.css: {len(raw)} variables, no divergences")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
