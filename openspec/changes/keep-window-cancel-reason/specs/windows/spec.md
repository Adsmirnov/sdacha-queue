## ADDED Requirements

### Requirement: Window cancellation reason
The system SHALL store the reason a teacher gives when cancelling a window and return it in `listWindows` responses; bookings in the window are cancelled with the normative reason "window cancelled" (REG-QUEUE-2 §2.5). Option 1 of proposal.md, pending the owner's decision.

#### Scenario: A student sees the window cancellation reason
- **GIVEN** the teacher cancelled the window with the reason "Lecturer is ill"
- **WHEN** the student calls `listWindows`
- **THEN** the window has `status = cancelled` and `cancelReason = "Lecturer is ill"`, while its booking has `cancelReason = "window cancelled"`
