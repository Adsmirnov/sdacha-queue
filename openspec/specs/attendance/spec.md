# attendance Specification

## Purpose
Attendance marking and the no-show counter. Norm: REG-QUEUE-2 §5 and §3.5. Contract: `api/openapi.yaml`, operations `setAttendance`, `resetNoShows`, `getMe`.

## Requirements

### Requirement: Marking attendance after the slot starts
The system SHALL let the window host mark attendance `attended` or `no_show` only after the slot has started (REG-QUEUE-2 §5.1).

#### Scenario: Before the slot starts
- **GIVEN** server time 13:59:59Z and a slot at 14:00:00Z
- **WHEN** the host marks attendance
- **THEN** the response is `409 SLOT_NOT_STARTED`

#### Scenario: A no-show
- **GIVEN** server time 14:05:00Z, an active booking for 14:00:00Z, `noShowCount = 1`
- **WHEN** the host marks `no_show`
- **THEN** the response is `200`, the student's `noShowCount = 2`, and self-booking is closed

### Requirement: Correcting a mark
The system SHALL let only a teacher correct a mark that has already been set; the no-show counter MUST be recomputed from the final marks (REG-QUEUE-2 §5.2–5.3).

#### Scenario: An assistant corrects a mark
- **GIVEN** the booking has `attendance = no_show`
- **WHEN** the assistant host sets `attended`
- **THEN** the response is `409 ATTENDANCE_ALREADY_SET`

#### Scenario: A teacher corrects a mark
- **GIVEN** the booking has `attendance = no_show` and `noShowCount = 2`
- **WHEN** the teacher sets `attended`
- **THEN** the response is `200`, `noShowCount = 1`

### Requirement: Cancelled bookings do not count
The system MUST NOT count cancelled bookings towards the no-show counter and MUST NOT allow attendance to be marked on them (REG-QUEUE-2 §5.3).

#### Scenario: Marking attendance on a cancelled booking
- **GIVEN** the booking is cancelled
- **WHEN** the host marks attendance
- **THEN** the response is `409 BOOKING_NOT_ACTIVE`

### Requirement: Lifting the restriction
The system SHALL let a teacher reset a student's no-show counter to zero (REG-QUEUE-2 §5.4).

#### Scenario: Resetting the counter
- **GIVEN** the student has `noShowCount = 2`
- **WHEN** the teacher calls `resetNoShows`
- **THEN** the response is `200`, `noShowCount = 0`, and self-booking is available again
