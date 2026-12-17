#!/usr/bin/env python3
"""The reglament edition in force — in one place.

The rule «the edition is chosen by the catalogue metadata (status: active, effective_from),
not by the highest number» must live in one file: five copies of the lookup would drift.
Standard library only.

    python3 tools/reglament.py     # prints which edition is in force
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REG_DIR = ROOT / "docs" / "reglament"

ACTIVE = re.compile(r"^status:\s*active\s*$", re.M)
SECTION = re.compile(r"^## §(\d+)\.", re.M)
POINT = re.compile(r"^(\d+\.\d+)\.\s", re.M)


def active_path() -> Path:
    active = [f for f in sorted(REG_DIR.glob("REG-*.md")) if ACTIVE.search(f.read_text(encoding="utf-8"))]
    if len(active) != 1:
        raise SystemExit(f"ERROR: {len(active)} editions in force, exactly one expected")
    return active[0]


def active_text() -> tuple[str, str]:
    path = active_path()
    return path.stem, path.read_text(encoding="utf-8")


def points(text: str) -> set[str]:
    return set(SECTION.findall(text)) | set(POINT.findall(text))


if __name__ == "__main__":
    name, body = active_text()
    print(f"{name}: clauses {len(points(body))}")
    sys.exit(0)
