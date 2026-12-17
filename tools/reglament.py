#!/usr/bin/env python3
"""Действующая редакция регламента — в одном месте.

Правило «редакцию выбирают по метаданным каталога (status: active, effective_from),
а не по наибольшему номеру» должно жить в одном файле: пять копий поиска разъедутся.
Только стандартная библиотека.

    python3 tools/reglament.py     # печатает, какая редакция действует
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
    """Файл действующей редакции. Их должна быть ровно одна."""
    active = [f for f in sorted(REG_DIR.glob("REG-*.md")) if ACTIVE.search(f.read_text(encoding="utf-8"))]
    if len(active) != 1:
        raise SystemExit(f"ОШИБКА: действующих редакций {len(active)}, ожидается ровно одна")
    return active[0]


def active_text() -> tuple[str, str]:
    """(идентификатор редакции, её текст)."""
    path = active_path()
    return path.stem, path.read_text(encoding="utf-8")


def points(text: str) -> set[str]:
    """Номера пунктов и разделов редакции: «3.4», «3»."""
    return set(SECTION.findall(text)) | set(POINT.findall(text))


if __name__ == "__main__":
    name, body = active_text()
    print(f"{name}: пунктов {len(points(body))}")
    sys.exit(0)
