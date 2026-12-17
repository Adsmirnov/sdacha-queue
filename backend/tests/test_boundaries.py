"""Boundary tests for thresholds: exactly at the boundary, one second before and one second after.

The expectations are written as numbers from the reglament (REG-QUEUE-2 §3.4, §4.1, §5.1), not by
calling functions from app.rules: a test must not compute the answer with the function it checks.
"""

from datetime import UTC, datetime, timedelta

import pytest
from conftest import ANNA, ASSIST

SLOT = "2026-12-03T14:00:00Z"
SLOT_T = datetime(2026, 12, 3, 14, 0, 0, tzinfo=UTC)

# (seconds until the slot starts, expected status)
LEAD_CASES = [(7201, 201), (7200, 201), (7199, 409)]


@pytest.mark.parametrize(("lead", "status"), LEAD_CASES)
def test_boundary__self_booking_lead_time(api, lead, status):
    w = api.window("2026-12-03T14:00:00Z", "2026-12-03T15:00:00Z")
    api.at((SLOT_T - timedelta(seconds=lead)).isoformat())
    r = api.book(ANNA, api.slot_at(w, SLOT))
    assert r.status_code == status, r.text
    if status == 409:
        assert r.json()["code"] == "TOO_LATE"


@pytest.mark.parametrize(("lead", "status"), [(7201, 200), (7200, 200), (7199, 409)])
def test_boundary__self_cancel_lead_time(api, lead, status):
    w = api.window("2026-12-03T14:00:00Z", "2026-12-03T15:00:00Z")
    b = api.book(ANNA, api.slot_at(w, SLOT)).json()
    api.at((SLOT_T - timedelta(seconds=lead)).isoformat())
    r = api.cancel(ANNA, b["id"])
    assert r.status_code == status, r.text


@pytest.mark.parametrize(("offset", "status"), [(-1, 409), (0, 200), (1, 200)])
def test_boundary__attendance_slot_start(api, offset, status):
    w = api.window("2026-12-03T14:00:00Z", "2026-12-03T15:00:00Z")
    b = api.book(ANNA, api.slot_at(w, SLOT)).json()
    api.at((SLOT_T + timedelta(seconds=offset)).isoformat())
    assert api.attend(ASSIST, b["id"], "attended").status_code == status


@pytest.mark.parametrize(("offset", "status"), [(-1, 409), (0, 201), (1, 201)])
def test_boundary__assignment_block_releases_at_slot_start(api, offset, status):
    """D-19: a booking stops blocking a new one for the assignment once the slot has started."""
    w = api.window("2026-12-03T14:00:00Z", "2026-12-03T15:00:00Z")
    fri = api.window("2026-12-04T14:00:00Z", "2026-12-04T15:00:00Z")
    api.book(ANNA, api.slot_at(w, SLOT), "hw-3")
    api.at((SLOT_T + timedelta(seconds=offset)).isoformat())
    assert api.book(ANNA, fri["slots"][0]["id"], "hw-3").status_code == status


def test_boundary__client_time_is_ignored(api):
    """§1.2: the server ignores the client time — the Date header does not affect the decision."""
    w = api.window("2026-12-03T14:00:00Z", "2026-12-03T15:00:00Z")
    api.at("2026-12-03T12:00:01Z")
    r = api.client.post(
        "/api/bookings",
        json={"slotId": api.slot_at(w, SLOT), "assignmentId": "hw-3"},
        headers={"X-User-Id": ANNA, "Date": "Thu, 03 Dec 2026 11:00:00 GMT"},
    )
    assert r.status_code == 409
