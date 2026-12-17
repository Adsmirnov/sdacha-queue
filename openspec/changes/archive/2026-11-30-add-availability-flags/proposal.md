# add-availability-flags — the server says whether a booking or a cancellation is possible

## Why

Found during the design step (`design/state-map.md` §5; the case log lives outside the repository).
The mockups show a slot «Запись закрыта» and a booking «Поздно отменять — обратитесь к принимающему»,
but contract v0.1.0 does not expose those states: `Slot` has only `taken` and `mine`, `Booking` only
`status`. To draw those states in advance the client would have to compute `startsAt − now ≥ 2 ч` from
the browser clock itself. The reglament forbids that: the moment of the check is the server time
(REG-QUEUE-2 §1.2), and `AGENTS.md` requires the UI to take the right to book and cancel from the
server response. Without this change the only option left is the worst one: the slot looks free, and
the refusal arrives after the click as `409 TOO_LATE`.

## What Changes

- `Slot.bookable` and `Slot.blockReason`: whether the **current user** can book the slot right now,
  and if not, which error code `createBooking` would answer with (`SLOT_TAKEN`, `WINDOW_CANCELLED`,
  `TOO_LATE`, `NO_SHOW_LIMIT`, `FORBIDDEN`). The one-booking-per-assignment rule (§3.2) does not
  depend on the slot — it depends on the chosen assignment and is still checked only at booking time.
- `Booking.cancellable` and `Booking.cancelBlockReason`: whether the current user can cancel the
  booking (`TOO_LATE`, `BOOKING_NOT_ACTIVE`, `FORBIDDEN`).
- Response header `X-Server-Time` (RFC 3339, UTC): the moment at which the flags were computed. The UI
  shows it and compares nothing against it.
- The flags are computed by the same rules code as the decisions of `createBooking` /
  `cancelBooking`, so the flag in `GET` and the `POST` outcome at the same moment agree. The flag is a
  hint for the interface; the decision is still made by `POST`, because the screen may be stale.

The shape of existing fields does not change; new fields are added as required in responses. No error
codes are added — existing `ErrorCode` values are used.

## Impact

- Specs: `windows` (slot availability), `booking` (cancellation flag).
- Contract `api/openapi.yaml`: schemas `Slot`, `Booking`, the `X-Server-Time` header, version 0.2.0.
- Backend: regenerate models (`backend/scripts/gen.sh`), flags in `app/rules.py`.
- Frontend: regenerate the client; the `SlotChip.closed` and `BookingCard.active-late` variants take
  their data from the flags (`design/state-map.md`).
