"""Rules of the reglament in force REG-QUEUE-2 — in one place.

Only pure functions here, no database and no clock: time comes as an argument.
Every function cites a reglament clause or an owner decision (D-NN). When a rule changes, the
reglament → the spec → the contract → this module change, in exactly that order (see AGENTS.md).
"""

from __future__ import annotations

from datetime import datetime, timedelta

SELF_SERVICE_LEAD = timedelta(hours=2)
"""The minimum lead time before a slot for self-booking and self-cancellation (§3.4, §4.1)."""

NO_SHOW_LIMIT = 2
"""The number of no-shows after which self-booking is closed (§3.5)."""

DEFAULT_SLOT_MINUTES = 15
"""The default slot length (§2.2, D-18)."""

WINDOW_CANCELLED_REASON = "window cancelled"
"""The cancellation reason for bookings when a window is cancelled (§2.5)."""

MAX_WINDOW = timedelta(hours=24)
"""A technical cap on the window length.

The reglament sets no limit; see the case log (outside the repository).
"""


def lead_time_ok(slot_starts_at: datetime, now: datetime) -> bool:
    """Self-booking (§3.4) and self-cancellation (§4.1) are allowed if at least 2 hours remain
    before the slot starts. Exactly 2 hours — allowed. Moments are compared without rounding (§1.2).
    """
    return slot_starts_at - now >= SELF_SERVICE_LEAD


def slot_started(slot_starts_at: datetime, now: datetime) -> bool:
    """The slot has started (§5.1) — from this moment attendance can be marked."""
    return now >= slot_starts_at


def blocks_new_booking_for_assignment(slot_starts_at: datetime, now: datetime) -> bool:
    """An active booking for an assignment blocks a new booking for the same assignment (§3.2)
    while its slot has not started. A slot counts as past from its start, even without an
    attendance mark (D-19).
    """
    return not slot_started(slot_starts_at, now)


def no_show_limit_reached(no_show_count: int) -> bool:
    """Two or more no-shows close self-booking (§3.5)."""
    return no_show_count >= NO_SHOW_LIMIT


def window_divisible(starts_at: datetime, ends_at: datetime, slot_minutes: int) -> bool:
    """The window length is a multiple of the slot length, slots with no gaps (§2.2)."""
    length = (ends_at - starts_at).total_seconds()
    return length > 0 and length % (slot_minutes * 60) == 0


def slot_bounds(starts_at: datetime, ends_at: datetime, slot_minutes: int) -> list[tuple[datetime, datetime]]:
    """Splitting a window into equal-length slots with no gaps (§2.2)."""
    step = timedelta(minutes=slot_minutes)
    bounds = []
    t = starts_at
    while t < ends_at:
        bounds.append((t, t + step))
        t += step
    return bounds


# ---- booking and cancellation decisions: one function for both POST and the GET flags --------
# Change add-availability-flags. createBooking/cancelBooking and the bookable/cancellable flags
# call the same functions, so the flag in GET and the POST outcome never disagree at the same moment.


def booking_block(
    *,
    role: str,
    self_service: bool,
    no_show_count: int,
    window_cancelled: bool,
    slot_taken: bool,
    slot_starts_at: datetime,
    now: datetime,
) -> str | None:
    """The code a booking of the slot is refused with, or ``None`` if the booking is possible.

    The order of checks matches the order of ``createBooking`` errors: the role, no-shows (§3.5,
    self-booking only), a cancelled window (§2.5), a taken slot (§3.3), the slot has started
    (D-21, for everyone), the 2-hour threshold (§3.4, self-booking only). The one-assignment rule
    (§3.2) depends on the chosen assignment and is checked separately — see
    ``blocks_new_booking_for_assignment``.
    """
    if role not in ("student", "teacher"):
        return "FORBIDDEN"
    if self_service and no_show_limit_reached(no_show_count):
        return "NO_SHOW_LIMIT"
    if window_cancelled:
        return "WINDOW_CANCELLED"
    if slot_taken:
        return "SLOT_TAKEN"
    if slot_started(slot_starts_at, now):  # D-21: nobody books a slot that has already started
        return "TOO_LATE"
    if self_service and not lead_time_ok(slot_starts_at, now):
        return "TOO_LATE"
    return None


def cancel_block(
    *,
    is_owner: bool,
    is_staff: bool,
    active: bool,
    attendance_set: bool,
    slot_starts_at: datetime,
    now: datetime,
) -> str | None:
    """The code a cancellation of the booking is refused with, or ``None``.

    Someone else's booking is cancelled only by the window host and a teacher (§4.3); a cancelled
    one — never; a booking with attendance marked — by nobody (§5.2, D-20: otherwise a cancellation
    would zero the no-show under §5.3); the owning student — no later than 2 hours before
    (§4.1–4.2). The cancellation reason (§4.3) depends on the request body and is checked in the
    cancellation use case, not here.
    """
    if not (is_owner or is_staff):
        return "FORBIDDEN"
    if not active:
        return "BOOKING_NOT_ACTIVE"
    if attendance_set:
        return "ATTENDANCE_ALREADY_SET"
    if not is_staff and not lead_time_ok(slot_starts_at, now):
        return "TOO_LATE"
    return None
