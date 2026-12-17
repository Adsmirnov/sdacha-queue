# keep-window-cancel-reason — the window cancellation reason is not lost

> Proposal only, not implemented. Found during the frontend step (the case log lives outside the
> repository; episode 6).

## Why

`cancelWindow` requires a `CancelRequest` body with a `reason` (the contract example is "Lecturer is ill"), but the server never stores or returns the reason: bookings in the window get the fixed reason
"window cancelled" (REG-QUEUE-2 §2.5), and the `Window` schema has no reason field. Checked against a live
backend: `cancelWindow(w-2, {reason: "Lecturer is ill"})` → `Window` has no reason field, the
student's booking has `cancelReason = "window cancelled"`.

The mockup `design/screens/student.html` shows the student "Reason: 'Lecturer is ill'". That text
is not served by the API; it is not implemented in the frontend — a neutral phrase is used instead.

It is also a contract defect: a required request field that affects nothing misleads the client («the
students will see the reason»).

## What Changes

The decision is the owner's; the options are:

1. `Window.cancelReason: string | null` — the server stores the reason and returns it in `listWindows`;
   bookings keep the normative reason "window cancelled" (§2.5).
2. Make the `cancelWindow` body optional and drop `reason` from the example — the window reason is not
   needed.

## Impact

- Contract: the `Window` schema (option 1) or `cancelWindow.requestBody` (option 2).
- Backend: the `windows` table, `service.cancel_window`.
- Frontend: show the reason in `WindowHeader.cancelled` (option 1).
