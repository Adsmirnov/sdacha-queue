## MODIFIED Requirements

### Requirement: Day schedule
The system SHALL return the day schedule to an assistant for the windows where they are the host, and to a teacher for all windows; a student gets `403` (REG-QUEUE-2 §6.2–6.3). If a slot has no active booking but has a cancelled one, the system SHALL return the latest cancelled booking in `DayEntry.booking`, with its cancellation reason (REG-QUEUE-2 §4.3).

#### Scenario: An assistant sees only their own windows
- **GIVEN** on the day there are two windows: the host of the first is the assistant, of the second the teacher
- **WHEN** the assistant calls `getDaySchedule`
- **THEN** the response contains only the slots of the first window

#### Scenario: The host sees a cancelled booking
- **GIVEN** a student booked a slot and cancelled the booking, and there are no other bookings for the slot
- **WHEN** the host calls `getDaySchedule` for that day
- **THEN** the slot has `booking.status = cancelled` and `booking.cancelReason` is filled in
