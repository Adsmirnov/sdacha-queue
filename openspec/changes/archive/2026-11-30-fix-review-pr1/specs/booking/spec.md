## ADDED Requirements

### Requirement: A booking with attendance marked cannot be cancelled
The system SHALL reject cancellation of a booking whose attendance is marked (`attended` or `no_show`) for any user: the response is `409 ATTENDANCE_ALREADY_SET`, and neither the booking nor the no-show counter changes. Only a teacher can correct the mark, by marking attendance again (REG-QUEUE-2 §5.2, §5.3; owner decision D-20).

#### Scenario: An assistant cancels a no-show booking
- **GIVEN** in the assistant's window a student booking is marked `no_show`, `noShowCount = 1`
- **WHEN** the assistant cancels it with a reason
- **THEN** the response is `409 ATTENDANCE_ALREADY_SET`, the booking is `active`, `noShowCount = 1`

#### Scenario: A teacher cancels a booking marked as attended
- **GIVEN** a booking is marked `attended`
- **WHEN** the teacher cancels it with a reason
- **THEN** the response is `409 ATTENDANCE_ALREADY_SET`

#### Scenario: The cancellation flag for a marked booking
- **GIVEN** a booking is marked `no_show`
- **WHEN** the host calls `getDaySchedule`
- **THEN** the booking has `cancellable = false`, `cancelBlockReason = ATTENDANCE_ALREADY_SET`

### Requirement: Booking a slot that has already started
The system SHALL reject booking a slot that has already started (`slot.startsAt ≤ serverNow`) for any user, including when a teacher books a student: the response is `409 TOO_LATE`. The 2-hour threshold does not apply to booking through a teacher (REG-QUEUE-2 §3.4; owner decision D-21).

#### Scenario: A teacher one minute before the start
- **GIVEN** server time 13:59:00Z and a free slot at 14:00:00Z
- **WHEN** the teacher books the student with `studentId`
- **THEN** the response is `201`

#### Scenario: A teacher at the moment of start
- **GIVEN** server time 14:00:00Z and a free slot at 14:00:00Z
- **WHEN** the teacher books the student with `studentId`
- **THEN** the response is `409 TOO_LATE`; the slot has `bookable = false`, `blockReason = TOO_LATE`
