/**
 * "API response → component variant": design/state-map.md rewritten as code.
 * Every function matches a section of the map; refusal texts come from there too, not from the
 * server `message`. The right to book and cancel comes only from the server flags
 * (`bookable`, `cancellable`); the moments "slot started / passed" are compared with
 * `X-Server-Time`, not with the browser clock (REG-QUEUE-2 §1.2).
 */
import type { Booking, DayEntry, ErrorCode, Role, Slot } from "./api/client";
import { fmtDay, fmtTime } from "./format";

/** Threshold from the reglament (§3.4, §4.1) — for the text "can cancel until HH:MM" only. The decision is the server flag. */
const LEAD_MS = 2 * 60 * 60 * 1000;
const at = (iso: string) => new Date(iso).getTime();

// ── 1. Slots ────────────────────────────────────────────────────────────────────────────

export type SlotVariant = "free" | "selected" | "taken" | "mine" | "closed" | "lost";
export interface SlotView {
  variant: SlotVariant;
  label: string;
  selectable: boolean;
}

export function slotView(
  slot: Slot,
  opts: { selectedId?: string | null; lostId?: string | null; mineTitle?: string | null } = {},
): SlotView {
  if (slot.id === opts.lostId) return { variant: "lost", label: "Just taken", selectable: false };
  if (slot.mine) return { variant: "mine", label: `Yours: ${opts.mineTitle ?? "booking"}`, selectable: false };
  if (slot.taken) return { variant: "taken", label: "Taken", selectable: false };
  if (!slot.bookable) return { variant: "closed", label: "Booking closed", selectable: false };
  if (slot.id === opts.selectedId) return { variant: "selected", label: "Selected", selectable: true };
  return { variant: "free", label: "Free", selectable: true };
}

// ── 2. My bookings ──────────────────────────────────────────────────────────────────────

export type BookingVariant = "active" | "active-late" | "cancelled" | "past";
export interface BookingView {
  variant: BookingVariant;
  tag: { text: string; tone: "ok" | "muted" | "danger" };
  note: string | null;
  canCancel: boolean;
}

export function bookingView(
  b: Booking,
  ctx: { serverNow: Date | null; host?: string; noShowCount?: number },
): BookingView {
  if (b.status === "cancelled") {
    return {
      variant: "cancelled",
      tag: { text: "Cancelled", tone: "muted" },
      // cancelReason = null only happens with self-cancellation: a host cannot cancel without a reason (§4.3).
      // The state map had no such row — see the case log (outside the repository), episode 3.
      note:
        b.cancelReason === null
          ? "You cancelled the booking. It does not count as a no-show."
          : `Cancelled: “${b.cancelReason}”. It does not count as a no-show.`,
      canCancel: false,
    };
  }
  const started = ctx.serverNow !== null && ctx.serverNow.getTime() >= at(b.startsAt);
  if (started) {
    if (b.attendance === "attended")
      return { variant: "past", tag: { text: "Attended", tone: "ok" }, note: null, canCancel: false };
    if (b.attendance === "no_show")
      return {
        variant: "past",
        tag: { text: "No-show", tone: "danger" },
        note: `No-shows in the course: ${ctx.noShowCount ?? 1} of 2 allowed for self-booking.`,
        canCancel: false,
      };
    return { variant: "past", tag: { text: "Passed", tone: "muted" }, note: "Awaiting the host's mark", canCancel: false };
  }
  if (b.cancellable) {
    return {
      variant: "active",
      tag: { text: "Active", tone: "ok" },
      note: `You can cancel on your own until ${fmtTime(new Date(at(b.startsAt) - LEAD_MS))}.`,
      canCancel: true,
    };
  }
  return {
    variant: "active-late",
    tag: { text: "Active", tone: "ok" },
    note:
      "Less than 2 hours before the start — you cannot cancel on your own. " +
      `Contact the host (${ctx.host ?? "the host"}) or a teacher.`,
    canCancel: false,
  };
}

// ── 3. Day schedule ─────────────────────────────────────────────────────────────────────

export type RowVariant = "empty" | "cancelled" | "upcoming" | "now" | "due" | "marked" | "marked-readonly";
export interface RowView {
  variant: RowVariant;
  status: string;
  /** Whether «Attended / No-show» can be clicked */
  markable: boolean;
  /** Whether the booking can be cancelled (host / teacher, with a reason §4.3) */
  cancellable: boolean;
  hint: string | null;
}

export function dayRowView(e: DayEntry, ctx: { role: Role; serverNow: Date | null }): RowView {
  const b = e.booking;
  if (!b) return { variant: "empty", status: "Free", markable: false, cancellable: false, hint: null };
  if (b.status === "cancelled")
    return {
      variant: "cancelled",
      status: "Cancelled",
      markable: false,
      cancellable: false,
      hint: `${b.cancelReason ?? "no reason"} · not a no-show`,
    };
  const now = ctx.serverNow?.getTime() ?? -Infinity;
  if (b.attendance !== null) {
    return ctx.role === "teacher"
      ? { variant: "marked", status: "Marked", markable: true, cancellable: false, hint: null }
      : {
          variant: "marked-readonly",
          status: "Marked",
          markable: false,
          cancellable: false,
          hint: "Attendance is already marked — only a teacher can correct it.",
        };
  }
  if (now < at(e.startsAt))
    return {
      variant: "upcoming",
      status: "Upcoming",
      markable: false,
      cancellable: true,
      hint: `Marking opens after ${fmtTime(e.startsAt)}`,
    };
  if (now < at(e.endsAt)) return { variant: "now", status: "Now", markable: true, cancellable: false, hint: null };
  return { variant: "due", status: "Passed", markable: true, cancellable: false, hint: null };
}

// ── 4. Errors → Banner ──────────────────────────────────────────────────────────────────

export type BannerKind = "error" | "warn" | "info" | "success";
export type ErrorPlace = "booking" | "cancel" | "attendance" | "any";
export interface BannerView {
  kind: BannerKind;
  title: string;
  body: string;
  /** What the interface does after showing the banner */
  then: "reload" | "goto-booking" | "mark-lost" | "relogin" | "none";
  reference: string | null;
  retry?: boolean;
}

export interface ErrorContext {
  place: ErrorPlace;
  slotStartsAt?: string;
  assignmentTitle?: string;
  existing?: Booking | null;
  host?: string;
  noShowCount?: number;
}

const REF: Partial<Record<ErrorCode, string>> = {
  SLOT_TAKEN: "§3.3",
  ASSIGNMENT_ALREADY_BOOKED: "§3.2",
  TOO_LATE: "§3.4",
  NO_SHOW_LIMIT: "§3.5",
  WINDOW_CANCELLED: "§2.5",
  SLOT_NOT_STARTED: "§5.1",
  ATTENDANCE_ALREADY_SET: "§5.2",
  REASON_REQUIRED: "§4.3",
  WINDOW_NOT_DIVISIBLE: "§2.2",
};

export function errorView(code: ErrorCode, ctx: ErrorContext): BannerView {
  const reference = REF[code] ? `${code} · reglament ${code === "TOO_LATE" && ctx.place === "cancel" ? "§4.2" : REF[code]}` : code;
  const t = ctx.slotStartsAt ? fmtTime(ctx.slotStartsAt) : "";
  switch (code) {
    case "SLOT_TAKEN":
      return {
        kind: "warn",
        title: `Slot ${t} was just taken`,
        body: "While you were choosing, another student booked it. The grid has been refreshed — pick another slot.",
        then: "mark-lost",
        reference,
      };
    case "ASSIGNMENT_ALREADY_BOOKED": {
      const ex = ctx.existing;
      const exT = ex ? fmtTime(ex.startsAt) : "another time";
      return {
        kind: "warn",
        title: `You are already booked for “${ctx.assignmentTitle ?? "this assignment"}”`,
        body:
          (ex ? `Your booking — ${fmtDay(ex.startsAt).toLowerCase()}, ${exT}. ` : "") +
          "One assignment can have only one active booking. " +
          `To submit at ${t}, cancel the booking at ${exT} first.`,
        then: "goto-booking",
        reference,
      };
    }
    case "TOO_LATE":
      return ctx.place === "cancel"
        ? {
            kind: "warn",
            title: "You can no longer cancel on your own",
            body: `Less than 2 hours before the start. Contact the host (${ctx.host ?? "the host"}) or a teacher.`,
            then: "reload",
            reference,
          }
        : {
            kind: "warn",
            title: "Less than 2 hours before the slot",
            body: "You can no longer book on your own. Contact the host or a teacher.",
            then: "reload",
            reference,
          };
    case "NO_SHOW_LIMIT":
      return {
        kind: "error",
        title: "Self-booking is closed",
        body: `You have ${ctx.noShowCount ?? 2} no-shows. A teacher can book you; they can also lift the restriction.`,
        then: "none",
        reference,
      };
    case "WINDOW_CANCELLED":
      return { kind: "warn", title: "Window cancelled", body: "Booking in this window is not possible. Choose another window.", then: "reload", reference };
    case "BOOKING_NOT_ACTIVE":
      return { kind: "info", title: "The booking is already cancelled", body: "The list has been refreshed.", then: "reload", reference };
    case "SLOT_NOT_STARTED":
      return { kind: "info", title: "The slot has not started yet", body: `Attendance can be marked after ${t}.`, then: "none", reference };
    case "ATTENDANCE_ALREADY_SET":
      return ctx.place === "cancel"
        ? {
            kind: "info",
            title: "Attendance is marked — the booking is not cancelled",
            body: "A teacher can correct the mark in the day schedule.",
            then: "reload",
            reference,
          }
        : { kind: "info", title: "The mark is already set", body: "A teacher can correct it.", then: "reload", reference };
    case "REASON_REQUIRED":
      return { kind: "error", title: "A reason is required", body: "Give a reason — the student will see it.", then: "none", reference };
    case "WINDOW_NOT_DIVISIBLE":
      return { kind: "error", title: "Check the form fields", body: "The window length must be a multiple of the slot length.", then: "none", reference };
    case "VALIDATION_ERROR":
      return { kind: "error", title: "Check the form fields", body: "The request failed server validation.", then: "none", reference };
    case "FORBIDDEN":
      return { kind: "error", title: "Not enough permissions", body: "This action is not available to you.", then: "none", reference };
    case "UNKNOWN_USER":
      return { kind: "error", title: "User not found", body: "Choose a user again.", then: "relogin", reference };
    case "NOT_FOUND":
      return { kind: "warn", title: "Booking or window not found", body: "They may have been deleted. The list has been refreshed.", then: "reload", reference };
    case "INTERNAL":
      return {
        kind: "error",
        title: "Could not save",
        body: "The server did not respond. Your choice is kept on screen — try again.",
        then: "none",
        reference,
        retry: true,
      };
  }
}

export function bookedView(b: Booking, ctx: { assignmentTitle: string; host: string }): BannerView {
  return {
    kind: "success",
    title: `You are booked: ${fmtDay(b.startsAt).toLowerCase()}, ${fmtTime(b.startsAt)}`,
    body: `${ctx.assignmentTitle} · hosted by ${ctx.host}. You can cancel until ${fmtTime(new Date(at(b.startsAt) - LEAD_MS))}.`,
    then: "reload",
    reference: null,
  };
}

// ── 5. Data loading ─────────────────────────────────────────────────────────────────────

export type LoadSurface = "users" | "assignments" | "windows" | "day";

const LOAD_TEXT: Record<LoadSurface, string> = {
  users: "Could not load the user list.",
  assignments: "Could not load the course assignments.",
  windows: "Could not load the windows and your bookings.",
  day: "Could not load the day schedule.",
};

export function loadErrorView(surface: LoadSurface): BannerView {
  return {
    kind: "error",
    title: "The server did not respond",
    body: `${LOAD_TEXT[surface]} Check that the backend is running and try again.`,
    then: "none",
    reference: "INTERNAL · network or 5xx",
    retry: true,
  };
}
