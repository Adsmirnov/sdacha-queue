# Backend «Очереди на сдачу»

FastAPI + SQLite. Форма обмена — `../api/openapi.yaml`, Pydantic-модели генерируются из него в `app/generated/` (руками не правим). Правила регламента REG-QUEUE-2 — в одном модуле `app/rules.py` со ссылками на §.

```sh
uv sync                                   # зависимости по uv.lock
sh scripts/gen.sh                         # модели из контракта
uv run pytest -q                          # сценарии OpenSpec, границы, гонка, schemathesis
uv run ruff check . && uv run ruff format --check .
SDACHA_DB=demo.db uv run uvicorn app.main:app_factory --factory --port 8000   # демо-данные при пустой БД
```

- Учебный вход — заголовок `X-User-Id` (`GET /api/users` даёт список).
- Своя схема FastAPI и Swagger отключены (`docs_url=None`, `openapi_url=None`): единственный источник формы — `api/openapi.yaml`, его же читает `schemathesis`. Версия приложения берётся из `info.version` контракта.
- Время — только с сервера. `SDACHA_NOW=2026-12-03T12:00:00Z` фиксирует часы для демонстрации; в тестах часы подменяются (`app.clock.FixedClock`).
- `SDACHA_DEMO=0` — без демо-данных. `SDACHA_CORS` — разрешённые источники для frontend (по умолчанию Vite на 5173).

Тесты лежат в `tests/`. `test_spec_*.py` — по одному тесту на сценарий `openspec/specs/*` (имя —
спецификация, требование и сценарий); `test_boundaries.py` — пороги ровно на границе и на секунду
раньше и позже, с ожиданиями числами из регламента; `test_concurrency.py` — четыре одновременных
записи на один слот через настоящий HTTP, успешна ровно одна; `test_contract.py` — schemathesis по
`api/openapi.yaml`: схема ответов, задокументированные статусы, 401 без входа; `test_tools.py` —
инструменты из `tools/`.
