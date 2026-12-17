"""Server clock.

Reglament rules compare moments in time by the server clock (REG-QUEUE-2 §1.2).
The rules code never calls ``datetime.now()`` itself: it receives the clock as a dependency,
so tests substitute the time and check boundaries to the second.
"""

from __future__ import annotations

import os
from datetime import UTC, datetime
from typing import Protocol


class Clock(Protocol):
    def now(self) -> datetime: ...


class SystemClock:
    def now(self) -> datetime:
        return datetime.now(UTC)


class FixedClock:
    def __init__(self, at: datetime) -> None:
        self.set(at)

    def set(self, at: datetime) -> None:
        if at.tzinfo is None:
            raise ValueError("FixedClock expects a timezone-aware time")
        self._at = at.astimezone(UTC)

    def now(self) -> datetime:
        return self._at


def clock_from_env() -> Clock:
    """``SDACHA_NOW=2026-12-03T12:00:00Z`` pins the time for a demo."""
    fixed = os.environ.get("SDACHA_NOW")
    if fixed:
        return FixedClock(datetime.fromisoformat(fixed.replace("Z", "+00:00")))
    return SystemClock()
