# booking Specification

## Purpose
Booking a slot and cancelling a booking. Norm: the reglament in force, REG-QUEUE-2 (§3, §4); numbers and whether the boundary is inclusive come from there. Contract: `api/openapi.yaml`, operations `createBooking`, `cancelBooking`, `listMyBookings`.

## Requirements

### Requirement: One student per slot
The system SHALL allow at most one active booking per slot; when concurrent requests target the same slot, exactly one succeeds (REG-QUEUE-2 §3.3).

#### Scenario: A second request for a taken slot
- **GIVEN** slot `w-1-0800` is free and students A and B have both chosen it
- **WHEN** their `createBooking` requests arrive at the same time
- **THEN** one receives `201`, the other `409 SLOT_TAKEN`, and the slot has exactly one active booking

### Requirement: One active booking per assignment
The system SHALL reject a student's booking for an assignment they already hold an active booking for on a slot that has not started — whether self-made or made by a teacher (REG-QUEUE-2 §3.2). A slot counts as past from its start time (owner decision D-19).

#### Scenario: A teacher does not bypass the one-assignment rule
- **GIVEN** the student has an active booking for ДЗ-3 on Thursday 14:00
- **WHEN** the teacher books them with `studentId` for ДЗ-3 on Friday
- **THEN** the response is `409 ASSIGNMENT_ALREADY_BOOKED`

#### Scenario: The slot has already started
- **GIVEN** server time 14:05:00Z, an active booking for ДЗ-3 at 14:00:00Z, attendance not marked
- **WHEN** the student books ДЗ-3 on a Friday slot
- **THEN** the response is `201`

#### Scenario: A second booking for the same assignment
- **GIVEN** the student has an active booking for ДЗ-3 on Thursday 14:00
- **WHEN** they book ДЗ-3 on Friday
- **THEN** the response is `409 ASSIGNMENT_ALREADY_BOOKED`, and no new booking is created

#### Scenario: Booking after a cancellation
- **GIVEN** the student's booking for ДЗ-3 is cancelled
- **WHEN** they book ДЗ-3 on another slot
- **THEN** the response is `201`

#### Scenario: Another assignment in the same window
- **GIVEN** the student has an active booking for ДЗ-3 in window `w-1`
- **WHEN** they book Лабораторная 2 on another slot of the same window
- **THEN** the response is `201` (owner decision D-04)

### Requirement: Self-booking lead time
The system SHALL allow self-booking only if `slot.startsAt − serverNow ≥ 7200` seconds, boundary inclusive; the client clock is not used (REG-QUEUE-2 §3.4, §1.2).

#### Scenario: Exactly at the boundary
- **GIVEN** server time 12:00:00Z and a slot starting at 14:00:00Z
- **WHEN** the student books
- **THEN** the response is `201`

#### Scenario: One second past the boundary
- **GIVEN** server time 12:00:01Z and a slot starting at 14:00:00Z
- **WHEN** the student books
- **THEN** the response is `409 TOO_LATE`

### Requirement: Restriction after no-shows
The system SHALL reject self-booking by a student with two or more no-shows in the course; a teacher MAY book such a student by passing `studentId` (REG-QUEUE-2 §3.5).

#### Scenario: A second no-show closes self-booking
- **GIVEN** the student has `noShowCount = 2`
- **WHEN** they book themselves
- **THEN** the response is `403 NO_SHOW_LIMIT`

#### Scenario: Booking through a teacher
- **GIVEN** the student has `noShowCount = 2` and there is a free slot in 3 hours
- **WHEN** the teacher books them with `studentId`
- **THEN** the response is `201`

### Requirement: Self-cancellation
The system SHALL let a student cancel their own active booking only if at least 7200 seconds remain before the slot starts, boundary inclusive; otherwise the response is `409 TOO_LATE`, telling them to contact the host (REG-QUEUE-2 §4.1–4.2).

#### Scenario: Cancelling exactly two hours before
- **GIVEN** server time 12:00:00Z and an active booking for 14:00:00Z
- **WHEN** the student cancels the booking
- **THEN** the response is `200`, `status = cancelled`, and the slot is free again

#### Scenario: Cancelling at 1:59:59
- **GIVEN** server time 12:00:01Z and an active booking for 14:00:00Z
- **WHEN** the student cancels the booking
- **THEN** the response is `409 TOO_LATE`, and the booking stays `active`

### Requirement: Cancellation by the host or a teacher
The system SHALL let the window host and a teacher cancel any active booking at any time, a reason being mandatory; such a cancellation MUST NOT increase the no-show counter (REG-QUEUE-2 §4.3).

#### Scenario: Cancellation without a reason
- **GIVEN** an assistant is the window host
- **WHEN** they cancel a booking without `reason`
- **THEN** the response is `422 REASON_REQUIRED`

#### Scenario: Someone else's window
- **GIVEN** an assistant is not the host of this window
- **WHEN** they cancel a booking in it
- **THEN** the response is `403 FORBIDDEN`

#### Scenario: Cancelling twice
- **GIVEN** the booking is already cancelled
- **WHEN** the student or the host cancels it again
- **THEN** the response is `409 BOOKING_NOT_ACTIVE`, and the cancellation reason is unchanged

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
