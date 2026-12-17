# Backend

FastAPI + SQLite. The wire format is `../api/openapi.yaml`; Pydantic models are generated from it
into `app/generated/` and never edited by hand. The REG-QUEUE-2 rules live in one module,
`app/rules.py`, with § references.

```sh
uv sync                                   # dependencies from uv.lock
sh scripts/gen.sh                         # models from the contract
uv run pytest -q                          # OpenSpec scenarios, boundaries, race, schemathesis
uv run ruff check . && uv run ruff format --check .
SDACHA_DB=demo.db uv run uvicorn app.main:app_factory --factory --port 8000   # demo data on an empty DB
```

- Auth is a stub: the `X-User-Id` header (`GET /api/users` lists the users).
- FastAPI's own schema and Swagger are off (`docs_url=None`, `openapi_url=None`): the single source
  of shape is `api/openapi.yaml`, and `schemathesis` reads the same file. The app version comes from
  the contract's `info.version`.
- Time comes from the server only. `SDACHA_NOW=2026-12-03T12:00:00Z` pins the clock for demos; in
  tests the clock is substituted (`app.clock.FixedClock`).
- `SDACHA_DEMO=0` skips demo data. `SDACHA_CORS` sets the origins allowed for the frontend (default:
  Vite on 5173).

Tests live in `tests/`. `test_spec_*.py` — one test per scenario in `openspec/specs/*` (the name is
the specification, requirement and scenario); `test_boundaries.py` — thresholds exactly at the
boundary and a second before and after, with expectations written as numbers from the reglament;
`test_concurrency.py` — four concurrent bookings for one slot over real HTTP, exactly one wins;
`test_contract.py` — schemathesis against `api/openapi.yaml`: response schema, documented statuses,
401 without a login; `test_tools.py` — the tools under `tools/`.
