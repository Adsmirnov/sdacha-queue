# Issue draft: temporarily close booking in a window

Filled in by the `.github/ISSUE_TEMPLATE/feature.yml` template. Not filed: it waits for the owner's
answers to PRD §7, questions 6–14 (`docs/product/PRD.md`). Until then the task is `needs-*`, not
`ready-for-review`.

## User story

As a teacher I want to temporarily close booking in one window and give a reason, so that students
do not book it while the window itself stays in the schedule. As a student I want to see that the
window is closed and why, so that I do not confuse it with a cancelled window or a taken slot.

## Reglament basis

Requires a reglament change or an owner decision: REG-QUEUE-2 has no clause about closing booking in
a published window (§2.4 only opens booking on publication). Proposed wording — for the owner to
decide, not decided here.

## Acceptance criteria (only what the owner's scenario already states)

- Given an open window with free slots, When the teacher closes booking in it with a reason,
  Then the window is not cancelled and stays in `listWindows` for the student.
- Given booking in the window is closed, When a student books its free slot,
  Then the booking is refused and no booking is created.
- Given booking in the window is closed, When a student calls `listWindows`,
  Then the window shows its own state «booking closed by the teacher» with the reason, different from
  a cancelled window, a taken slot and a slot closed for another reason.
- Given the window was closed and then reopened, When a student books a free slot,
  Then the usual rules apply (§3.2–3.5).

Open (owner, PRD §7): who closes, whether a teacher can still book a student, existing bookings,
the order of refusals, the reason rules, edge cases, the day schedule, the term.

## Expected in the contract

Two teacher operations (close, reopen) or one with a flag; a window state field and its reason in
`Window`; a new `ErrorCode` for booking a closed window and a new `Slot.blockReason` value; the
`info.version` bump (an enum value added to a response is a breaking change for clients).

## Out of scope

Closing many windows at once, notifications, approvals, moving bookings.
