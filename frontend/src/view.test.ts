/**
 * Tests of "API response → component variant". One check — one row of design/state-map.md;
 * the test name carries the map section and condition. Data is built from the contract types.
 */
import { describe, expect, it } from "vitest";
import type { Booking, DayEntry, Slot } from "./api/client";
import { bookingView, dayRowView, errorView, loadErrorView, slotView } from "./view";

const slot = (over: Partial<Slot> = {}): Slot => ({
  id: "w-1-1500",
  startsAt: "2026-12-03T12:00:00Z",
  endsAt: "2026-12-03T12:15:00Z",
  taken: false,
  mine: false,
  bookingId: null,
  bookable: true,
  blockReason: null,
  ...over,
});

const booking = (over: Partial<Booking> = {}): Booking => ({
  id: "b-1",
  windowId: "w-1",
  slotId: "w-1-1500",
  startsAt: "2026-12-03T12:00:00Z",
  studentId: "u-st-1",
  assignmentId: "hw-3",
  status: "active",
  cancelReason: null,
  attendance: null,
  cancellable: true,
  cancelBlockReason: null,
  ...over,
});

const entry = (b: Booking | null): DayEntry => ({
  slotId: "w-1-1500",
  windowId: "w-1",
  startsAt: "2026-12-03T12:00:00Z",
  endsAt: "2026-12-03T12:15:00Z",
  hostId: "u-as-1",
  booking: b,
  studentName: b ? "Anna Smirnova" : null,
  assignmentTitle: b ? "HW-3. Interpolation" : null,
});

const BEFORE = new Date("2026-12-03T11:00:00Z");
const DURING = new Date("2026-12-03T12:05:00Z");
const AFTER = new Date("2026-12-03T12:30:00Z");

describe("state-map §1 slots", () => {
  it("taken=false, bookable=true → free “Free”", () => {
    expect(slotView(slot())).toEqual({ variant: "free", label: "Free", selectable: true });
  });
  it("selected by the user → selected", () => {
    expect(slotView(slot(), { selectedId: "w-1-1500" }).variant).toBe("selected");
  });
  it("taken=true, mine=false → taken, not selectable", () => {
    expect(slotView(slot({ taken: true, bookable: false, blockReason: "SLOT_TAKEN" }))).toMatchObject({ variant: "taken", selectable: false });
  });
  it("mine=true → mine “Yours: …”", () => {
    expect(slotView(slot({ taken: true, mine: true, bookable: false }), { mineTitle: "HW-3" }).label).toBe("Yours: HW-3");
  });
  it("taken=false, bookable=false → closed “Booking closed” (server flag, not the browser clock)", () => {
    expect(slotView(slot({ bookable: false, blockReason: "TOO_LATE" }))).toMatchObject({ variant: "closed", label: "Booking closed", selectable: false });
  });
  it("after 409 SLOT_TAKEN on this slot → lost “Just taken”", () => {
    expect(slotView(slot({ taken: true }), { lostId: "w-1-1500" }).variant).toBe("lost");
  });
});

describe("state-map §2 my bookings", () => {
  it("active, cancellable=true → active, “cancel until HH:MM” = startsAt − 2 h in MSK", () => {
    const v = bookingView(booking(), { serverNow: BEFORE });
    expect(v.variant).toBe("active");
    expect(v.canCancel).toBe(true);
    expect(v.note).toBe("You can cancel on your own until 13:00.");
  });
  it("active, cancellable=false, slot has not started → active-late, the button is disabled, §4.2 text", () => {
    const v = bookingView(booking({ cancellable: false, cancelBlockReason: "TOO_LATE" }), { serverNow: BEFORE, host: "Maria Orlova" });
    expect(v.variant).toBe("active-late");
    expect(v.canCancel).toBe(false);
    expect(v.note).toContain("Contact the host (Maria Orlova)");
  });
  it("status=cancelled → cancelled with the reason and “does not count as a no-show”", () => {
    const v = bookingView(booking({ status: "cancelled", cancellable: false, cancelReason: "window cancelled" }), { serverNow: BEFORE });
    expect(v.variant).toBe("cancelled");
    expect(v.note).toBe("Cancelled: “window cancelled”. It does not count as a no-show.");
  });
  it("status=cancelled, cancelReason=null (self-cancellation) → “You cancelled the booking”, no “no reason”", () => {
    const v = bookingView(booking({ status: "cancelled", cancellable: false, cancelReason: null }), { serverNow: BEFORE });
    expect(v.note).toBe("You cancelled the booking. It does not count as a no-show.");
  });
  it("slot has passed, attendance=no_show → past “No-show” and the no-show counter", () => {
    const v = bookingView(booking({ attendance: "no_show", cancellable: false }), { serverNow: AFTER, noShowCount: 1 });
    expect(v.tag.text).toBe("No-show");
    expect(v.note).toContain("1 of 2");
  });
  it("slot has passed, attendance=null → past “Awaiting the host's mark”", () => {
    expect(bookingView(booking({ cancellable: false }), { serverNow: AFTER }).note).toBe("Awaiting the host's mark");
  });
  it("the server decides cancellable: flag true at any browser time → can cancel", () => {
    // The browser clock is not used in the test at all; the server flag is the only source of the right.
    expect(bookingView(booking({ cancellable: true }), { serverNow: BEFORE }).canCancel).toBe(true);
    expect(bookingView(booking({ cancellable: false }), { serverNow: BEFORE }).canCancel).toBe(false);
  });
});

describe("state-map §3 day schedule", () => {
  it("booking=null → empty “Free”", () => {
    expect(dayRowView(entry(null), { role: "assistant", serverNow: BEFORE }).variant).toBe("empty");
  });
  it("booking.status=cancelled → cancelled “… · not a no-show”", () => {
    const v = dayRowView(entry(booking({ status: "cancelled", cancelReason: "Asked to reschedule" })), { role: "assistant", serverNow: BEFORE });
    expect(v).toMatchObject({ variant: "cancelled", hint: "Asked to reschedule · not a no-show", markable: false });
  });
  it("active, slot has not started → upcoming, marking disabled, can cancel", () => {
    expect(dayRowView(entry(booking()), { role: "assistant", serverNow: BEFORE })).toMatchObject({ variant: "upcoming", markable: false, cancellable: true });
  });
  it("active, slot is running → now, can mark", () => {
    expect(dayRowView(entry(booking()), { role: "assistant", serverNow: DURING })).toMatchObject({ variant: "now", markable: true });
  });
  it("active, slot has passed, attendance=null → due, can mark", () => {
    expect(dayRowView(entry(booking()), { role: "assistant", serverNow: AFTER })).toMatchObject({ variant: "due", markable: true });
  });
  it("attendance≠null, assistant → read-only with the §5.2 hint", () => {
    const v = dayRowView(entry(booking({ attendance: "attended" })), { role: "assistant", serverNow: AFTER });
    expect(v).toMatchObject({ variant: "marked-readonly", markable: false });
  });
  it("attendance≠null, teacher → can correct", () => {
    expect(dayRowView(entry(booking({ attendance: "no_show" })), { role: "teacher", serverNow: AFTER })).toMatchObject({ variant: "marked", markable: true });
  });
});

describe("state-map §4 errors → Banner", () => {
  it("409 ASSIGNMENT_ALREADY_BOOKED → warn, “Go to the booking”, code and §3.2", () => {
    const v = errorView("ASSIGNMENT_ALREADY_BOOKED", {
      place: "booking",
      slotStartsAt: "2026-12-03T12:30:00Z",
      assignmentTitle: "HW-3. Interpolation",
      existing: booking({ startsAt: "2026-12-03T14:00:00Z" }),
    });
    expect(v.kind).toBe("warn");
    expect(v.title).toBe("You are already booked for “HW-3. Interpolation”");
    expect(v.body).toContain("To submit at 15:30, cancel the booking at 17:00 first.");
    expect(v.then).toBe("goto-booking");
    expect(v.reference).toBe("ASSIGNMENT_ALREADY_BOOKED · reglament §3.2");
  });
  it("409 SLOT_TAKEN → the slot is marked lost and the window is re-read", () => {
    expect(errorView("SLOT_TAKEN", { place: "booking", slotStartsAt: "2026-12-03T12:30:00Z" })).toMatchObject({ then: "mark-lost", title: "Slot 15:30 was just taken" });
  });
  it("409 ATTENDANCE_ALREADY_SET on cancellation — a marked booking is not cancelled (§5.2, D-20)", () => {
    const v = errorView("ATTENDANCE_ALREADY_SET", { place: "cancel" });
    expect(v.title).toBe("Attendance is marked — the booking is not cancelled");
    expect(v.reference).toBe("ATTENDANCE_ALREADY_SET · reglament §5.2");
  });

  it("409 TOO_LATE on booking and on cancellation — different texts and clauses (§3.4 / §4.2)", () => {
    expect(errorView("TOO_LATE", { place: "booking" }).reference).toBe("TOO_LATE · reglament §3.4");
    const c = errorView("TOO_LATE", { place: "cancel", host: "Maria Orlova" });
    expect(c.reference).toBe("TOO_LATE · reglament §4.2");
    expect(c.title).toBe("You can no longer cancel on your own");
  });
  it("401 UNKNOWN_USER → back to the user selection screen", () => {
    expect(errorView("UNKNOWN_USER", { place: "any" }).then).toBe("relogin");
  });
  it("every contract code has a row in the map (the switch is exhaustive)", () => {
    const codes = [
      "UNKNOWN_USER", "FORBIDDEN", "NOT_FOUND", "VALIDATION_ERROR", "WINDOW_NOT_DIVISIBLE", "REASON_REQUIRED",
      "SLOT_TAKEN", "ASSIGNMENT_ALREADY_BOOKED", "TOO_LATE", "NO_SHOW_LIMIT", "WINDOW_CANCELLED",
      "BOOKING_NOT_ACTIVE", "SLOT_NOT_STARTED", "ATTENDANCE_ALREADY_SET", "INTERNAL",
    ] as const;
    for (const code of codes) expect(errorView(code, { place: "any" }).title, code).toBeTruthy();
  });
  it("500 INTERNAL → the choice is kept, banner with a “Try again” button", () => {
    expect(errorView("INTERNAL", { place: "booking" })).toMatchObject({
      kind: "error",
      then: "none",
      retry: true,
      body: "The server did not respond. Your choice is kept on screen — try again.",
    });
  });
});

describe("state-map §6 data loading", () => {
  it("load failure — its own text per surface, retry available", () => {
    expect(loadErrorView("users").body).toContain("user list");
    expect(loadErrorView("assignments").body).toContain("course assignments");
    expect(loadErrorView("windows").body).toContain("windows and your bookings");
    expect(loadErrorView("day").body).toContain("day schedule");
    expect(loadErrorView("windows")).toMatchObject({ kind: "error", title: "The server did not respond", retry: true });
  });
});
