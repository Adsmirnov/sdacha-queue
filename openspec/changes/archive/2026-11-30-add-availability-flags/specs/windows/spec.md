## ADDED Requirements

### Requirement: Slot booking availability
The system SHALL report in every slot of the `listWindows` response whether the current user can book that slot right now: `bookable` and `blockReason` — the code `createBooking` would answer with. The flags are computed at the server time given in the `X-Server-Time` header, by the same rules as booking (REG-QUEUE-2 §1.2, §2.5, §3.3–3.5). The client clock is not used.

#### Scenario: A free slot exactly at the threshold
- **GIVEN** server time 12:00:00Z, a free slot at 14:00:00Z, and the student has no no-shows
- **WHEN** the student calls `listWindows`
- **THEN** the slot has `bookable = true`, `blockReason = null`, and the header is `X-Server-Time: 2026-12-03T12:00:00Z`

#### Scenario: A free slot one second past the threshold
- **GIVEN** server time 12:00:01Z and a free slot at 14:00:00Z
- **WHEN** the student calls `listWindows`
- **THEN** the slot has `bookable = false`, `blockReason = TOO_LATE`

#### Scenario: A taken slot
- **GIVEN** the slot is taken by another student
- **WHEN** the student calls `listWindows`
- **THEN** the slot has `bookable = false`, `blockReason = SLOT_TAKEN`

#### Scenario: Two no-shows
- **GIVEN** the student has `noShowCount = 2`
- **WHEN** they call `listWindows`
- **THEN** every slot has `bookable = false`, `blockReason = NO_SHOW_LIMIT`: `createBooking` makes this check first

#### Scenario: A cancelled window
- **GIVEN** the teacher has cancelled the window
- **WHEN** the student calls `listWindows`
- **THEN** the slots of that window have `bookable = false`, `blockReason = WINDOW_CANCELLED`

#### Scenario: A teacher past the threshold
- **GIVEN** server time 12:00:01Z and a free slot at 14:00:00Z
- **WHEN** the teacher calls `listWindows`
- **THEN** the slot has `bookable = true`: the §3.4 threshold applies to self-booking only

#### Scenario: The flag matches the booking outcome
- **GIVEN** any slot and any moment of server time
- **WHEN** a user calls `listWindows` and then, at the same moment, `createBooking` for that slot with an assignment that has no active booking
- **THEN** `bookable = true` if and only if the response is `201`; otherwise the error `code` equals `blockReason`
