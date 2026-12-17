# State map: API → component → text and action

The bridge between designer and developer. One row of the map = one observable state of the
[`api/openapi.yaml`](../api/openapi.yaml) response. The developer picks a component variant only by
this map; if an API response matches no row, that is a defect of the design or of the contract, not a
reason to improvise.

Refusal texts reference clauses of [REG-QUEUE-2](../docs/reglament/REG-QUEUE-2.md). The screen shows
MSK time; the API uses UTC. `{…}` — a value substituted from the data.

## 1. Slots (`GET /api/windows` → `Window.slots[]`)

- `Window.status = cancelled` — the whole `WindowHeader` in the `cancelled` variant, no grid is shown;
  caption «Окно отменено» and the reason from its bookings; no action.
- `taken = false`, `bookable = true` — variant `free`, caption «Свободен», the action is to select
  it (radio button).
- the same, selected by the user — `selected`, «Выбран», button «Записаться на {HH:MM}».
- `taken = true`, `mine = false` — `taken`, «Занят», no action (`disabled`).
- `mine = true` — `mine`, caption «Ваша: {Assignment.title}» (the assignment comes from
  `GET /api/bookings/my` by `slotId`); no action, a link to the booking card.
- `taken = false`, `bookable = false` — `closed`, «Запись закрыта»; no action, the legend says «Меньше
  2 часов до начала» (§3.4).
- after `409 SLOT_TAKEN` on this slot — `lost` (taken and a red outline), «Только что заняли»;
  re-read the window and drop the selection.

## 2. My bookings (`GET /api/bookings/my` → `Booking`)

- `status = active`, `cancellable = true` — `active`, text «Отменить самостоятельно можно до
  {startsAt − 2 ч}.», action «Отменить запись» → confirm in the card: «Да, отменить» / «Оставить».
- `status = active`, `cancellable = false`, the slot has not started — `active-late`, text «До начала
  меньше 2 часов — отменить самостоятельно нельзя. Обратитесь к принимающему ({host}) или
  преподавателю.» (§4.2); the button is `aria-disabled` + `aria-describedby` on the text.
- `status = cancelled` — `cancelled`, text «Отменена: «{cancelReason}». Неявкой не считается.»
  (§2.5, §4.3), no action.
- the slot is past, `attendance = attended` — `past`, mark «Пришёл».
- the slot is past, `attendance = no_show` — `past`, mark «Не пришёл» and «Неявок в курсе:
  {noShowCount} из 2 допустимых для самостоятельной записи.» (§3.5, §5.3).
- the slot is past, `attendance = null` — `past`, «Ждёт отметки принимающего».

## 3. Day schedule (`GET /api/schedule/day` → `DayEntry`)

- `booking = null` — `empty`, «Свободно».
- `booking.status = cancelled` — `cancelled`, the name is struck through, «Отменена» + «{cancelReason}
  · не неявка».
- active, the slot has not started — `upcoming`, «Отметка — после {HH:MM}»; action «Отменить…» → a
  reason field (mandatory, §4.3).
- active, the slot is running (`startsAt ≤ now < endsAt`) — `now`, the row is highlighted and marked
  «· сейчас»; action — the «Пришёл / Не пришёл» segment.
- active, the slot is past, `attendance = null` — `due`, «Прошёл»; the «Пришёл / Не пришёл» segment.
- `attendance ≠ null`, the user is an assistant — `marked` (read-only), «Отметка уже поставлена —
  исправить её может преподаватель.» (§5.2), the segment is `disabled`.
- `attendance ≠ null`, the user is a teacher — `marked`, the segment is active (correction).

## 4. Errors (`Error.code`) → `Banner`

The banner variant is chosen by `code`; the heading and text come from here, not from the server's
`message`. The last line of the banner is the code itself and the reglament clause, in a small
monospace font.

- 409 `SLOT_TAKEN` (booking) — `warn` banner, heading «Слот {HH:MM} только что заняли»: «Пока вы
  выбирали, на него записался другой студент. Сетка обновлена — выберите другой слот.» (§3.3).
  Action: re-read the window, the slot → `lost`.
- 409 `ASSIGNMENT_ALREADY_BOOKED` (booking) — `warn`, «На «{Assignment.title}» вы уже записаны»:
  «Ваша запись — {дата}, {HH:MM}. На одно задание можно иметь только одну активную запись. Чтобы
  сдать в {новое время}, сначала отмените запись на {HH:MM}.» (§3.2). Action: «Перейти к записи на
  {HH:MM}» (focus the card).
- 409 `TOO_LATE` (booking) — `warn`, «До начала слота меньше 2 часов»: «Самостоятельно записаться
  уже нельзя. Обратитесь к принимающему или преподавателю.» (§3.4). Action: re-read the window.
- 409 `TOO_LATE` (cancellation) — `warn`, «Отменить самостоятельно уже нельзя»: «До начала меньше
  2 часов. Обратитесь к принимающему ({host}) или преподавателю.» (§4.2). Action: re-read my
  bookings → `active-late`.
- 403 `NO_SHOW_LIMIT` (booking) — `error`, «Самостоятельная запись закрыта»: «У вас {noShowCount}
  неявки. Записаться можно через преподавателя; он же может снять ограничение.» (§3.5, §5.4).
- 409 `WINDOW_CANCELLED` (booking) — `warn`, «Окно отменено»: «Запись в это окно невозможна. Выберите
  другое окно.» (§2.5). Action: re-read the windows.
- 409 `BOOKING_NOT_ACTIVE` (cancellation, attendance) — `info`, «Запись уже отменена»: «Список
  обновлён.» Action: re-read.
- 409 `SLOT_NOT_STARTED` (attendance) — `info`, «Слот ещё не начался»: «Явку можно отметить после
  {HH:MM}.» (§5.1).
- 409 `ATTENDANCE_ALREADY_SET` (attendance) — `info`, «Отметка уже поставлена»: «Исправить её может
  преподаватель.» (§5.2). Action: the segment → read-only.
- 409 `ATTENDANCE_ALREADY_SET` (cancellation) — `info`, «Явка уже отмечена — запись не отменяется»:
  «Исправить отметку может преподаватель в списке на день.» (§5.2, D-20). Action: re-read the
  schedule.
- 422 `REASON_REQUIRED` (cancellation by the host) — a field error with no heading, «Укажите причину —
  её увидит студент.» (§4.3). Action: focus the field.
- 422 `WINDOW_NOT_DIVISIBLE` (creating a window) — a field error with no heading, «Длина окна должна
  делиться на длину слота.» (§2.2). Action: focus «Окончание».
- 422 `VALIDATION_ERROR` (any form) — a form-level error, «Проверьте поля формы». Action: show field
  errors.
- 403 `FORBIDDEN` (any) — `error`, «Недостаточно прав»: «Это действие вам недоступно.»
- 401 `UNKNOWN_USER` (any) — no banner. Action: go to the user selection screen.
- 404 `NOT_FOUND` (any) — `warn`, «Запись или окно не найдены»: «Возможно, их уже удалили. Список
  обновлён.» Action: re-read.
- 500 `INTERNAL` or network (any) — `error`, «Не удалось сохранить»: «Сервер не ответил. Ваш выбор
  сохранён на экране — повторите попытку.» Action: «Повторить».
- 201 `Booking` (booking) — `success`, «Вы записаны: {дата}, {HH:MM}»: «{Assignment.title} · принимает
  {host}. Отменить можно до {startsAt − 2 ч}.» Action: refresh the grid and «Мои записи».

## 5. What the contract is missing (handed to the developer)

> **Resolved** in contract 0.2.0 by the change
> `openspec/changes/archive/2026-11-30-add-availability-flags`: items 1–2 — the fields
> `Slot.bookable`/`blockReason`, `Booking.cancellable`/`cancelBlockReason` and the `X-Server-Time`
> header. Below is the original finding, left unedited.

Found while checking the screens against `api/openapi.yaml` v0.1.0. The design shows these states, but
the contract does not serve them:

1. **A slot «Запись закрыта» cannot be told from a free one.** `Slot` has only `taken` and `mine`, and
   the response carries no server time. Without it the client would compute the threshold by the
   browser clock — exactly what the reglament forbids (§1.2: the moment of the check is the server
   time). Proposal: `Slot.bookable: boolean` (the server accounts for §3.4 and §3.5) and a
   `serverTime` header or field in the responses.
2. **«Можно отменить до 15:00» / «поздно отменять» cannot be derived from `Booking`.** Proposal:
   `Booking.cancellable: boolean` for the current user (§4.1–4.3).
3. **«Принимает Пётр Петров»** needs a separate `GET /api/users` and a join by `hostId` — acceptable,
   but worth writing explicitly into the frontend tasks.

Until items 1–2 are decided, the frontend does **not** show closed/late in advance: the slot looks
free, and the refusal arrives as `409 TOO_LATE` and is shown by a banner from section 4. That works,
but it is the worst option for the user.

## 6. Loading data

While there is no response, the surface shows loading rather than emptiness: for a student a skeleton
grid of 12 slots (`aria-busy`), for the day schedule — «Загружаем список на день…», for user
selection — «Загружаем список пользователей…».

Failed to load (network or 5xx) — an `error` `Banner` headed «Сервер не ответил» with a «Повторить»
button; the link at the bottom of the banner is `INTERNAL · сеть или 5xx`. Each surface has its own
text: the user list — «Не удалось загрузить список пользователей.»; the course assignments — «Не
удалось загрузить задания курса.»; windows and my bookings — «Не удалось загрузить окна приёма и
ваши записи.»; the day schedule — «Не удалось загрузить список на день.».

Empty states: for a student — «На этой неделе окон нет. Преподаватель публикует окна заранее —
загляньте позже»; in the day schedule — «На этот день окон приёма нет».
