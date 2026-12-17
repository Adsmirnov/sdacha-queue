# Очередь на сдачу

Сервис, где студенты записываются на сдачу домашних заданий к преподавателю и ассистентам: окна,
слоты, запись, отмена, неявки. Учебный проект курса «AI-driven разработка», но устроен как рабочий:
правило из регламента курса доходит до кода, теста и экрана, и на каждом шаге остаётся след,
который проверяет машина.

![Экран студента: окна и слоты](design/png/student-desktop.png)

## Посмотреть за две минуты

```sh
# backend: демо-данные и фиксированные часы
cd backend && uv sync
SDACHA_DB=demo.db SDACHA_NOW=2026-12-03T10:30:00Z uv run uvicorn app.main:app_factory --factory --port 8000

# frontend — во втором терминале
cd frontend && npm ci && npm run dev        # http://localhost:5173
```

Вход учебный, без пароля: на экране список пользователей, выберите Анну — она видит окна и слоты:
свободные, занятые и закрытые по сроку; у Бориса видны свои записи. Время берётся с сервера (заголовок
`X-Server-Time`), поэтому `SDACHA_NOW` сдвигает всю картину, а часы браузера на неё не влияют.

## Одно правило через весь репозиторий

Регламент `REG-QUEUE-2` §3.4: «Самостоятельная запись возможна, если до начала слота осталось
не менее 2 часов (ровно за 2 часа — можно)». Норма записана в
[`docs/reglament/REG-QUEUE-2.md`](docs/reglament/REG-QUEUE-2.md), а из неё в
[`openspec/specs/booking/spec.md`](openspec/specs/booking/spec.md) выросло требование «Порог
самостоятельной записи» со сценариями «Ровно на границе» и «На секунду позже границы».

Дальше правило видно в коде. В [`api/openapi.yaml`](api/openapi.yaml) у слота есть поля `bookable`
и `blockReason`, а в `ErrorCode` — код `TOO_LATE` со ссылкой на §3.4. В
[`backend/app/rules.py`](backend/app/rules.py) порог проверяет `lead_time_ok`, её же зовёт
`booking_block` — поэтому флаг в списке слотов и ответ на запись всегда совпадают. Границы закреплены
в [`backend/tests/test_boundaries.py`](backend/tests/test_boundaries.py):
`LEAD_CASES = [(7201, 201), (7200, 201), (7199, 409)]` — за секунду до порога, ровно на пороге, за
секунду после. Что видит студент, когда сервер ответил `TOO_LATE`, описано в
[`design/state-map.md`](design/state-map.md).

Правило меняется в таком порядке: спецификация → контракт → код. `python3 tools/check_refs.py`
проверяет, что ни одна ссылка не оторвалась: каждое требование и каждый код ошибки указывают на
существующий пункт действующего регламента.

## Что проверяется машиной

```sh
python3 tools/check_refs.py                                      # трассировка: 31 пункт, 3 спеки, 15 кодов ошибок
npx -y @fission-ai/openspec@2.2.0 validate --all --strict        # структура спецификаций: 19 требований, 45 сценариев
npx -y @redocly/cli@2.85.0 lint api/openapi.yaml                 # контракт: 11 путей, 12 операций
(cd backend && uv run pytest -q)                                 # 97 тестов: сценарии спек, границы, гонка, schemathesis
(cd frontend && npm run typecheck && npm run lint && npm test)   # типы из контракта, 28 тестов карты состояний
```

В CI к этому добавлены сквозные тесты в браузере (Playwright), проверка контраста токенов дизайна
и перегенерация моделей и клиента из контракта — `git diff` после генерации должен быть пуст.
Всего восемь workflow, они лежат в [`.github/workflows/`](.github/workflows/).

## Что здесь ещё есть

- **Агент работает по правилам, а не по памяти.** [`AGENTS.md`](AGENTS.md) — источники правды и
  границы правки; [`.skills/rule-change/SKILL.md`](.skills/rule-change/SKILL.md) — навык «как менять
  правило записи»: вход, что менять, что нельзя, какие проверки запустить.
- **MCP-сервер проекта** — [`tools/mcp/`](tools/mcp/README.md): агенту отдаются ресурсы (регламент,
  спеки, контракт, навык) и инструменты (поиск по регламенту, пункты для задачи, трассировка).
  Проверка: `python3 tools/mcp/selftest.py`.
- **Дизайн — тоже код**: [`design/`](design/README.md) — токены, компоненты, макеты экранов и карта
  состояний; frontend импортирует `design/tokens.css` и `design/components.css` без копий.
- **AI-шаги в CI** — [`tools/ai/`](tools/ai/): ревью pull request, вопросы к issue, расхождения
  документации, заметки к релизу. Провайдер — любой OpenAI-совместимый
  ([`docs/process/PROVIDERS.md`](docs/process/PROVIDERS.md)), клиент для вызовов вне CI —
  [`tools/llm.py`](tools/llm.py). Без ключа модели шаг пишет «пропущен» и ничего не блокирует —
  детерминированные проверки работают всегда.
- **Поддержка и её качество** — [`tools/support/`](tools/support/) и [`evals/`](evals/README.md):
  поиск по регламенту на BM25 с фильтром применимости редакций, golden-набор из 48 вопросов и
  порог регрессии в `evals/gate.yaml`.
- **Два предложения без реализации** — `openspec/changes/`: дефекты, найденные по ходу работы и
  доведённые до proposal. Образцы завершённых изменений — в `openspec/changes/archive/`.

## Куда идти дальше

- агенту — [`AGENTS.md`](AGENTS.md) и [`.mcp.json`](.mcp.json);
- разработчику — [`docs/process/WORKFLOW.md`](docs/process/WORKFLOW.md) (восемь этапов от issue до
  релиза), [`backend/README.md`](backend/README.md), [`frontend/README.md`](frontend/README.md);
- дизайнеру — [`design/README.md`](design/README.md);
- тому, кто хочет понять замысел, — [`docs/product/PRD.md`](docs/product/PRD.md) и
  [`docs/product/owner-decisions.md`](docs/product/owner-decisions.md).
