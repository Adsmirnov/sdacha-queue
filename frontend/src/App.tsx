import { useCallback, useEffect, useState } from "react";
import { api, setCurrentUser, type Assignment, type User } from "./api/client";
import { fmtTime } from "./format";
import { Student } from "./Student";
import { TeacherDay } from "./TeacherDay";
import { Banner, IconSprite } from "./ui";
import { loadErrorView } from "./view";

const ROLE_LABEL: Record<User["role"], string> = { student: "студент", assistant: "ассистент", teacher: "преподаватель" };
const STORAGE_KEY = "sdacha.userId";

/** Данные с сервера: пока ответа нет — загрузка, а не «пусто» (DESIGN.md §6). */
type LoadState = "loading" | "ready" | "error";

/** Учебный вход (D-12): выбор пользователя из GET /api/users, без пароля. */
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
    // Первый заход: список пользователей, затем сохранённый вход из localStorage.
    // Загрузка с сервера — внешняя система; setState вызывается после await, не синхронно.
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
      <a className="skip-link" href="#content">К содержанию</a>
      <header className="topbar">
        <div className="topbar__in">
          <div className="brand">
            <span className="brand__mark" aria-hidden="true" />
            Очередь на сдачу
          </div>
          {me && (
            <div className="whoami">
              {serverTime && (
                <span className="server-time" data-testid="server-time">
                  Время сервера: <span className="num">{fmtTime(serverTime)}</span> МСК
                </span>
              )}
              <span>{me.name}</span>
              <span className="role-tag">{ROLE_LABEL[me.role]}</span>
              <button type="button" className="small link-button" onClick={() => login(null)}>
                Сменить пользователя
              </button>
            </div>
          )}
        </div>
      </header>

      {!me && (
        <main id="content" className="page">
          <div className="page__head">
            <h1>Кто вы?</h1>
            <p className="muted">Учебный вход без пароля: выберите пользователя.</p>
          </div>
          {usersState === "loading" && (
            <p className="muted" aria-busy="true">Загружаем список пользователей…</p>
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
                Повторить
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
              <p className="muted" aria-busy="true">Загружаем задания курса…</p>
            </main>
          )}
          {assignmentsState === "error" && (
            <main id="content" className="page">
              <Banner view={loadErrorView("assignments")}>
                <button type="button" className="btn btn--secondary" onClick={() => void loadAssignments()}>
                  Повторить
                </button>
              </Banner>
            </main>
          )}
          {assignmentsState === "ready" && assignments.length === 0 && (
            <main id="content" className="page">
              <p className="muted">В курсе пока нет заданий — записываться не на что. Загляните позже.</p>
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
