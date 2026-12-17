# fix-review-pr1 — response to the review of PR #1

## Why

The review of PR #1 (`add-availability-flags`) found two rules the code had fixed without an owner
decision:

1. The window host could cancel a booking after it was marked as a no-show — the cancelled booking
   dropped out of the no-show counter (§5.3), so an assistant effectively corrected the mark, which by
   §5.2 only a teacher may do.
2. The consistency test pinned a teacher's booking onto an already started slot (`201`) — an open
   question in the PRD, №4.

The owner decided: D-20 and D-21 (`docs/product/owner-decisions.md`).

## What Changes

- Nobody cancels a booking whose attendance is marked (`attended` or `no_show`): `409
  ATTENDANCE_ALREADY_SET` (§5.2, D-20); `cancellable = false` with that reason.
- Nobody books an already started slot (`startsAt ≤ serverNow`), a teacher included: `409 TOO_LATE`
  (D-21). The 2-hour threshold (§3.4) still applies to self-booking only.
- No new `ErrorCode` is added: `ATTENDANCE_ALREADY_SET` already exists (for `setAttendance`); it gets
  the D-20 basis and a place in `cancelBooking`.

## Impact

- `api/openapi.yaml`: descriptions of `createBooking`, `cancelBooking`, `Slot.blockReason`,
  `Booking.cancelBlockReason`.
- `backend/app/rules.py`: `booking_block`, `cancel_block`; `backend/app/service.py`.
- `frontend/src/view.ts`, `design/state-map.md`: the refusal text for cancelling a marked booking.
