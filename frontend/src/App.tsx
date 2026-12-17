import { useCallback, useEffect, useState } from "react";
import { api, setCurrentUser, type Assignment, type User } from "./api/client";
import { fmtTime } from "./format";
import { Student } from "./Student";
import { TeacherDay } from "./TeacherDay";
import { Banner, IconSprite } from "./ui";
import { loadErrorView } from "./view";

const ROLE_LABEL: Record<User["role"], string> = { student: "student", assistant: "assistant", teacher: "teacher" };
const STORAGE_KEY = "sdacha.userId";

type LoadState = "loading" | "ready" | "error";

/** Course sign-in (D-12): pick a user from GET /api/users, no password. */
export function App() {
  const [users, setUsers] = useState<User[]>([]);
  const [usersState, setUsersState] = useState<LoadState>("loading");
  const [assignments, setAssignments] = useState<Assignment[]>([]);
  const [assignmentsState, setAssignmentsState] = useState<LoadState>("loading");
  const [me, setMe] = useState<User | null>(null);
  const [serverTime, setServerTime] = useState<Date | null>(null);

  const loadUsers = useCallback(async (): Promise<User[] | null> => {
    try {
      const { data } = await api.GET("/api/users");
      if (!data) {
        setUsersState("error");
        return null;
      }
      setUsers(data);
      setUsersState("ready");
      return data;
    } catch {
      setUsersState("error");
      return null;
    }
  }, []);

  const loadAssignments = useCallback(async () => {
    setAssignmentsState("loading");
    try {
      const { data } = await api.GET("/api/assignments");
      if (!data) {
        setAssignmentsState("error");
        return;
      }
      setAssignments(data);
      setAssignmentsState("ready");
    } catch {
      setAssignmentsState("error");
    }
  }, []);

  const login = useCallback(
    (u: User | null) => {
      setCurrentUser(u?.id ?? null);
      if (u) localStorage.setItem(STORAGE_KEY, u.id);
      else localStorage.removeItem(STORAGE_KEY);
      setMe(u);
      if (u) void loadAssignments();
    },
    [loadAssignments],
  );

  useEffect(() => {
    // Loading from the server is an external system; setState runs after await, not synchronously.
    // eslint-disable-next-line react-hooks/set-state-in-effect
    void loadUsers().then((data) => {
      const saved = localStorage.getItem(STORAGE_KEY);
      const found = data?.find((u) => u.id === saved);
      if (found) login(found);
    });
  }, [loadUsers, login]);

  const onServerTime = useCallback((t: Date | null) => setServerTime(t), []);

  return (
    <>
      <IconSprite />
      <a className="skip-link" href="#content">Skip to content</a>
      <header className="topbar">
        <div className="topbar__in">
          <div className="brand">
            <span className="brand__mark" aria-hidden="true" />
            Sdacha Queue
          </div>
          {me && (
            <div className="whoami">
              {serverTime && (
                <span className="server-time" data-testid="server-time">
                  Server time: <span className="num">{fmtTime(serverTime)}</span> MSK
                </span>
              )}
              <span>{me.name}</span>
              <span className="role-tag">{ROLE_LABEL[me.role]}</span>
              <button type="button" className="small link-button" onClick={() => login(null)}>
                Switch user
              </button>
            </div>
          )}
        </div>
      </header>

      {!me && (
        <main id="content" className="page">
          <div className="page__head">
            <h1>Who are you?</h1>
            <p className="muted">Course sign-in without a password: choose a user.</p>
          </div>
          {usersState === "loading" && (
            <p className="muted" aria-busy="true">Loading the user list…</p>
          )}
          {usersState === "error" && (
            <Banner view={loadErrorView("users")}>
              <button
                type="button"
                className="btn btn--secondary"
                onClick={() => {
                  setUsersState("loading");
                  void loadUsers();
                }}
              >
                Try again
              </button>
            </Banner>
          )}
          {usersState === "ready" && (
            <div className="panel stack" style={{ maxWidth: 480 }}>
              {users.map((u) => (
                <button key={u.id} type="button" className="btn btn--secondary btn--block" onClick={() => login(u)}>
                  {u.name} · {ROLE_LABEL[u.role]}
                </button>
              ))}
            </div>
          )}
        </main>
      )}

      {me?.role === "student" && (
        <>
          {assignmentsState === "loading" && (
            <main id="content" className="page">
              <p className="muted" aria-busy="true">Loading the course assignments…</p>
            </main>
          )}
          {assignmentsState === "error" && (
            <main id="content" className="page">
              <Banner view={loadErrorView("assignments")}>
                <button type="button" className="btn btn--secondary" onClick={() => void loadAssignments()}>
                  Try again
                </button>
              </Banner>
            </main>
          )}
          {assignmentsState === "ready" && assignments.length === 0 && (
            <main id="content" className="page">
              <p className="muted">No assignments in the course yet — nothing to book. Check back later.</p>
            </main>
          )}
          {assignmentsState === "ready" && assignments.length > 0 && (
            <Student key={me.id} me={me} users={users} assignments={assignments} onServerTime={onServerTime} />
          )}
        </>
      )}
      {me && me.role !== "student" && <TeacherDay key={me.id} me={me} users={users} onServerTime={onServerTime} />}
    </>
  );
}
