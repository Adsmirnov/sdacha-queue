# Glossary

One concept — one word. The code and the API use the identifier given in parentheses.

- **Окно приёма** (`window`) — the interval in which a host accepts submissions (for example,
  Thu 15:00–18:00). Created by a teacher. Not «пара», not «смена», not «сессия».
- **Слот** (`slot`) — a fixed-length part of a window (15 minutes by default) for one student. Not
  «ячейка», not «строка».
- **Запись** (`booking`) — a student, a slot and an assignment. Statuses: `active`, `cancelled`. Not
  «бронь», not «заявка».
- **Активная запись** (`status=active`) — a booking that has not been cancelled. A past slot with an
  active booking is still a booking with status `active`; "past" is a matter of time.
- **Задание** (`assignment`) — a homework or lab of the course submitted in a slot. Not «работа», not
  «таск».
- **Принимающий** (`host`) — the teacher or assistant assigned to the window. Not «экзаменатор».
- **Преподаватель** (`role=teacher`) — the course owner; opens windows and sees everything.
- **Ассистент** (`role=assistant`) — hosts in their own windows. Not «TA», not «помощник».
- **Студент** (`role=student`) — books a slot.
- **Явка** (`attendance`) — the mark made after the slot starts: `attended` or `no_show`, `null`
  before it is set. Not «посещаемость».
- **Неявка** (`no_show`) — a booking marked as not attended. A cancelled booking is never a no-show.
  Not «прогул».
- **Счётчик неявок** (`noShowCount`) — the number of no-shows a student has in the course; at ≥ 2,
  self-booking is closed.
- **Список на день** (`schedule/day`) — the slots and bookings of the day for a host. Not «журнал»,
  not «расписание».
- **Порог записи и отмены** — at least 2 hours before the slot starts, boundary inclusive
  (REG-QUEUE-2 §3.4, §4.1). Not «за 2 часа» without «не менее».
- **Момент проверки** (`now`) — the server time in UTC at the moment a request is handled; the
  client clock is not used.
- **Редакция регламента** (`REG-QUEUE-N`) — a version of the document with `status` and
  `effective_from` metadata; the edition in force at the moment of the check applies. Not
  «последняя версия».
