# day-schedule-shows-cancelled — the day schedule shows cancelled bookings

> Proposal only, not implemented. Found during the frontend step (the case log lives outside the
> repository; episode 5).

## Why

`design/state-map.md` §3 and the mockup `design/screens/teacher-day.html` show a cancelled booking row
in the day schedule: "Oleg Zuev — Cancelled · 'Asked to reschedule' · not a no-show". The host needs it to
stop waiting for a student who cancelled and to see the reason (REG-QUEUE-2 §4.3, §6.2–6.3).

The contract neither promises nor forbids it: `DayEntry.booking` has type `Booking | null`, and
`Booking.status` allows `cancelled`. The backend returns active bookings only (`service.day_schedule`:
`b.status = 'active'`), so the state-map row «`booking.status = cancelled`» is unreachable: after a
cancellation the slot looks "Free". Checked against a live backend: after `cancelBooking` for
`w-1-1600`, `getDaySchedule` returns `booking = null`.

## What Changes

- `getDaySchedule`: if a slot has no active booking, `DayEntry.booking` is the latest cancelled booking
  of that slot (with `cancelReason`), otherwise `null`. An active booking still takes priority.
- State this explicitly in the contract (the `DayEntry.booking` description) and in a `windows`
  scenario.

## Impact

- Specification `windows`, requirement «Day schedule».
- Contract: the `DayEntry.booking` description only; the shape does not change.
- Backend: the query in `service.day_schedule`; a scenario test.
- Frontend: no changes — the `AttendanceRow.cancelled` variant already exists (`src/view.ts`, test
  «booking.status=cancelled → cancelled»).

## Open question for the owner

Whether to show a cancelled booking when another student has since booked the same slot (currently no:
the active booking wins).
