import { useCallback, useEffect, useMemo, useState } from "react";
import { api, asApiError, serverTimeOf, type DayEntry, type User } from "./api/client";
import { fmtDay, fmtTime, msDay } from "./format";
import { Banner, Icon } from "./ui";
import { dayRowView, errorView, loadErrorView, type BannerView } from "./view";

interface Props {
  me: User;
  users: User[];
  onServerTime: (t: Date | null) => void;
}

/** The day schedule — design/screens/teacher-day.html. */
export function TeacherDay({ me, users, onServerTime }: Props) {
  const [day, setDay] = useState<string | null>(null);
  const [entries, setEntries] = useState<DayEntry[]>([]);
  const [serverNow, setServerNow] = useState<Date | null>(null);
  const [banner, setBanner] = useState<{ view: BannerView; retry?: () => void } | null>(null);
  const [reasonFor, setReasonFor] = useState<string | null>(null);
  const [reason, setReason] = useState("");
  const [reasonError, setReasonError] = useState<string | null>(null);
  const [loadState, setLoadState] = useState<"loading" | "ready" | "error">("loading");
  const [pending, setPending] = useState(false);

  const hostName = useCallback((id: string) => users.find((u) => u.id === id)?.name ?? id, [users]);

  const load = useCallback(
    async (d: string | null) => {
      try {
        // The first request cannot go without a date: the default date comes from X-Server-Time in /api/bookings/my.
        // After setDay the effect re-runs with the date — the list is not loaded twice.
        if (!d) {
          const probe = await api.GET("/api/bookings/my");
          const now = serverTimeOf(probe.response);
          if (!now) {
            setLoadState("error");
            return;
          }
          setDay(msDay(now));
          return;
        }
        const { data, response } = await api.GET("/api/schedule/day", { params: { query: { date: d } } });
        const now = serverTimeOf(response);
        setServerNow(now);
        onServerTime(now);
        if (!data) {
          setLoadState("error");
          return;
        }
        setEntries(data.entries);
        setLoadState("ready");
      } catch {
        setLoadState("error");
      }
    },
    [onServerTime],
  );

  useEffect(() => {
    // Loading from the server is an external system; setState runs after await, not synchronously.
    // eslint-disable-next-line react-hooks/set-state-in-effect
    void load(day);
  }, [load, day]);

  const groups = useMemo(() => {
    const m = new Map<string, DayEntry[]>();
    for (const e of entries) m.set(e.windowId, [...(m.get(e.windowId) ?? []), e]);
    return [...m.entries()];
  }, [entries]);

  async function mark(e: DayEntry, attendance: "attended" | "no_show") {
    if (!e.booking || pending) return;
    setPending(true);
    const { error } = await api.PUT("/api/bookings/{bookingId}/attendance", {
      params: { path: { bookingId: e.booking.id } },
      body: { attendance },
    });
    setPending(false);
    setBanner(
      error
        ? {
            view: errorView(asApiError(error).code, { place: "attendance", slotStartsAt: e.startsAt }),
            retry: () => void mark(e, attendance),
          }
        : null,
    );
    await load(day);
  }

  async function cancel(e: DayEntry) {
    if (!e.booking || pending) return;
    setPending(true);
    const { error } = await api.POST("/api/bookings/{bookingId}/cancel", {
      params: { path: { bookingId: e.booking.id } },
      body: { reason },
    });
    setPending(false);
    if (error) {
      const err = asApiError(error);
      if (err.code === "REASON_REQUIRED") {
        setReasonError("Give a reason — the student will see it.");
        return;
      }
      setBanner({ view: errorView(err.code, { place: "cancel" }), retry: () => void cancel(e) });
    } else {
      setBanner(null);
    }
    setReasonFor(null);
    setReason("");
    setReasonError(null);
    await load(day);
  }

  return (
    <main id="content" className="page">
      <div className="page__head">
        <h1>Day schedule</h1>
        <div className="field" style={{ gridAutoFlow: "column", alignItems: "center", gap: "var(--space-3)" }}>
          <label htmlFor="day">Date</label>
          <input id="day" type="date" value={day ?? ""} onChange={(ev) => ev.target.value && setDay(ev.target.value)} />
        </div>
      </div>

      {banner && (
        <Banner view={banner.view}>
          {banner.retry && (
            <button type="button" className="btn btn--secondary" onClick={banner.retry}>
              Try again
            </button>
          )}
        </Banner>
      )}
      {loadState === "loading" && (
        <p className="muted" aria-busy="true">Loading the day schedule…</p>
      )}
      {loadState === "error" && (
        <Banner view={loadErrorView("day")}>
          <button
            type="button"
            className="btn btn--secondary"
            onClick={() => {
              setLoadState("loading");
              void load(day);
            }}
          >
            Try again
          </button>
        </Banner>
      )}
      {loadState === "ready" && groups.length === 0 && <p className="muted">No windows on this day.</p>}

      {groups.map(([windowId, rows]) => {
        const start = rows[0].startsAt;
        const end = rows[rows.length - 1].endsAt;
        const booked = rows.filter((r) => r.booking?.status === "active");
        const came = booked.filter((r) => r.booking?.attendance === "attended").length;
        const missed = booked.filter((r) => r.booking?.attendance === "no_show").length;
        return (
          <section key={windowId} className="stack" aria-labelledby={`${windowId}-title`} style={{ marginTop: "var(--space-6)" }}>
            <div className="window-header">
              <h2 id={`${windowId}-title`} className="window-header__date">{fmtDay(start)}</h2>
              <span className="window-header__time">{fmtTime(start)}–{fmtTime(end)}</span>
              <span className="window-header__meta">
                {rows[0].hostId === me.id ? "your window" : `hosted by ${hostName(rows[0].hostId)}`}
              </span>
              <span className="window-header__stats">
                booked {booked.length} · attended {came} · no-shows {missed}
              </span>
            </div>
            <table className="day-table">
              <caption className="visually-hidden">Bookings of the window {fmtTime(start)}–{fmtTime(end)}</caption>
              <thead>
                <tr>
                  <th scope="col">Time</th>
                  <th scope="col">Student</th>
                  <th scope="col">Assignment</th>
                  <th scope="col">Status</th>
                  <th scope="col">Attendance</th>
                </tr>
              </thead>
              <tbody>
                {rows.map((e) => {
                  const v = dayRowView(e, { role: me.role, serverNow });
                  const t = fmtTime(e.startsAt);
                  if (v.variant === "empty")
                    return (
                      <tr key={e.slotId} className="row--empty" data-testid={`row-${e.slotId}`} data-variant={v.variant}>
                        <th scope="row">{t}</th>
                        <td className="cell-who" colSpan={4}>Free</td>
                      </tr>
                    );
                  const att = e.booking?.attendance ?? null;
                  return (
                    <tr
                      key={e.slotId}
                      className={v.variant === "now" ? "row--now" : v.variant === "cancelled" ? "row--cancelled" : undefined}
                      data-testid={`row-${e.slotId}`}
                      data-variant={v.variant}
                    >
                      <th scope="row">{t}</th>
                      <td className="cell-who who">{e.studentName}</td>
                      <td className="cell-what">{e.assignmentTitle}</td>
                      <td className="cell-status">
                        {v.cancellable && me.role !== "student" ? (
                          reasonFor === e.slotId ? (
                            <form
                              className={`field${reasonError ? " field--error" : ""}`}
                              onSubmit={(ev) => {
                                ev.preventDefault();
                                void cancel(e);
                              }}
                            >
                              <label htmlFor={`reason-${e.slotId}`} className="small">Cancellation reason</label>
                              <input
                                id={`reason-${e.slotId}`}
                                value={reason}
                                autoFocus
                                aria-describedby={reasonError ? `reason-err-${e.slotId}` : undefined}
                                onChange={(ev) => setReason(ev.target.value)}
                              />
                              {reasonError && <span className="field__error" id={`reason-err-${e.slotId}`}>{reasonError}</span>}
                              <button className="btn btn--danger-quiet" type="submit" disabled={pending}>
                                Cancel booking
                              </button>
                            </form>
                          ) : (
                            <button
                              className="btn btn--secondary"
                              type="button"
                              disabled={pending}
                              onClick={() => {
                                setReasonFor(e.slotId);
                                setReasonError(null);
                              }}
                            >
                              Cancel…
                            </button>
                          )
                        ) : v.variant === "cancelled" ? (
                          <>
                            <span className="status-tag status-tag--muted">Cancelled</span> <span className="small muted">{v.hint}</span>
                          </>
                        ) : (
                          <span className="muted">{v.status}</span>
                        )}
                      </td>
                      <td className="cell-att">
                        {v.variant === "upcoming" ? (
                          <span className="small muted">
                            <Icon id="lock" /> {v.hint}
                          </span>
                        ) : v.variant === "cancelled" ? null : (
                          <div
                            className="seg"
                            role="radiogroup"
                            aria-label={`Attendance: ${e.studentName}, ${t}`}
                            title={v.hint ?? undefined}
                          >
                            <label>
                              <input
                                type="radio"
                                name={`att-${e.slotId}`}
                                value="attended"
                                checked={att === "attended"}
                                disabled={!v.markable || pending}
                                onChange={() => void mark(e, "attended")}
                              />
                              <span><Icon id="check" />Attended</span>
                            </label>
                            <label>
                              <input
                                type="radio"
                                name={`att-${e.slotId}`}
                                value="no_show"
                                checked={att === "no_show"}
                                disabled={!v.markable || pending}
                                onChange={() => void mark(e, "no_show")}
                              />
                              <span><Icon id="x" />No-show</span>
                            </label>
                          </div>
                        )}
                      </td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </section>
        );
      })}
    </main>
  );
}
