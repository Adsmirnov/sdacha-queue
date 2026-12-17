## ADDED Requirements

### Requirement: Cancellation availability flag
The system SHALL report in every booking of the response whether the current user can cancel it right now: `cancellable` and `cancelBlockReason` — the code `cancelBooking` would answer with. The self-cancellation threshold applies to a student and does not apply to the window host or a teacher (REG-QUEUE-2 §4.1–4.3, §1.2).

#### Scenario: Exactly two hours before
- **GIVEN** server time 12:00:00Z and the student's active booking for 14:00:00Z
- **WHEN** the student calls `listMyBookings`
- **THEN** the booking has `cancellable = true`, `cancelBlockReason = null`

#### Scenario: At 1:59:59
- **GIVEN** server time 12:00:01Z and the student's active booking for 14:00:00Z
- **WHEN** the student calls `listMyBookings`
- **THEN** the booking has `cancellable = false`, `cancelBlockReason = TOO_LATE`

#### Scenario: The host past the threshold
- **GIVEN** server time 13:30:00Z and an active booking for 14:00:00Z in the assistant's window
- **WHEN** the assistant calls `getDaySchedule`
- **THEN** the booking has `cancellable = true`

#### Scenario: A cancelled booking
- **GIVEN** the booking is cancelled
- **WHEN** the student calls `listMyBookings`
- **THEN** the booking has `cancellable = false`, `cancelBlockReason = BOOKING_NOT_ACTIVE`

#### Scenario: The flag matches the cancellation outcome
- **GIVEN** any booking and any moment of server time
- **WHEN** the user calls `listMyBookings` and then, at the same moment, `cancelBooking` for that booking
- **THEN** `cancellable = true` if and only if the response is `200`; otherwise the error `code` equals `cancelBlockReason`
