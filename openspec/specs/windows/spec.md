# windows Specification

## Purpose
Appointment windows, slots and the day schedule. Norm: REG-QUEUE-2 §2 and §6. Contract: `api/openapi.yaml`, operations `createWindow`, `listWindows`, `cancelWindow`, `getDaySchedule`.

## Requirements

### Requirement: Creating a window
The system SHALL let only a teacher create a window with a host — a teacher or an assistant; the window is split into back-to-back slots of equal length (REG-QUEUE-2 §2.1–2.3).

#### Scenario: The owner's example
- **GIVEN** a teacher
- **WHEN** they create a window 12:00Z–15:00Z with 15-minute slots and an assistant as host
- **THEN** the response is `201`, the window has 12 slots, all with `taken = false`

#### Scenario: An assistant cannot open a window
- **GIVEN** an assistant
- **WHEN** they call `createWindow`
- **THEN** the response is `403 FORBIDDEN`

### Requirement: Slot length must divide the window
The system MUST reject a window whose length is not a multiple of the slot length (REG-QUEUE-2 §2.2).

#### Scenario: 50 minutes of 15-minute slots
- **GIVEN** a teacher
- **WHEN** they create a window 12:00Z–12:50Z with 15-minute slots
- **THEN** the response is `422 WINDOW_NOT_DIVISIBLE`

### Requirement: Cancelling a window
The system SHALL, when a teacher cancels a window, cancel all of its active bookings with the reason "window cancelled"; these cancellations MUST NOT count as no-shows (REG-QUEUE-2 §2.5).

#### Scenario: A window with three bookings
- **GIVEN** a window with three active bookings
- **WHEN** the teacher cancels the window
- **THEN** the window is `cancelled`, the three bookings are `cancelled` with the reason "window cancelled", and the no-show counters are unchanged

#### Scenario: Booking a cancelled window
- **GIVEN** the window is cancelled
- **WHEN** a student books its slot
- **THEN** the response is `409 WINDOW_CANCELLED`, and no booking is created (REG-QUEUE-2 §2.5, §3.1)

### Requirement: Visibility for a student
The system MUST NOT reveal to a student who booked someone else's slot; the student sees that the slot is taken and their own bookings (REG-QUEUE-2 §6.1).

#### Scenario: Someone else's taken slot
- **GIVEN** a slot is taken by student B
- **WHEN** student A calls `listWindows`
- **THEN** the slot has `taken = true`, `mine = false`, and `bookingId` is absent or `null`

### Requirement: Day schedule
The system SHALL return the day schedule to an assistant for the windows where they are the host, and to a teacher for all windows; a student gets `403` (REG-QUEUE-2 §6.2–6.3).

#### Scenario: An assistant sees only their own windows
- **GIVEN** on the day there are two windows: the host of the first is the assistant, of the second the teacher
- **WHEN** the assistant calls `getDaySchedule`
- **THEN** the response contains only the slots of the first window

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
