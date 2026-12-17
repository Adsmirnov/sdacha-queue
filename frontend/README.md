# Frontend

Vite + React + TypeScript. API types are generated from `../api/openapi.yaml` (`openapi-typescript`
→ `src/api/schema.d.ts`), requests go through `openapi-fetch`. Styles are `../design/tokens.css` and
`../design/components.css` — no copies and no local colours. Component variants are chosen by
`../design/state-map.md` (code in `src/view.ts`, tests in `src/view.test.ts`).

## Running

```sh
# 1. backend with demo data and a pinned clock (from backend/)
cd ../backend && uv sync
SDACHA_DB=demo.db SDACHA_NOW=2026-12-03T10:30:00Z uv run uvicorn app.main:app_factory --factory --port 8000

# 2. frontend (from frontend/, in another terminal)
npm ci
npm run dev            # http://localhost:5173, /api is proxied to 127.0.0.1:8000
```

Demo data is created on an empty database; to start over, delete `backend/demo.db`. A different
backend address: `SDACHA_BACKEND=http://127.0.0.1:8001 npm run dev`.

## Checks

`npm run gen && git diff --exit-code src/api` — the client matches the contract. `npm run typecheck`
— the code fits the generated types. `npm run lint` — eslint; a lint rule forbids hand-written API
types like `interface Slot`. `npm test` — vitest over `state-map.md` rows: a map row → a component
variant. `npx playwright install chromium && npm run e2e` — browser end-to-end tests against a local
backend on 8010 with `SDACHA_NOW`.

## Rules

- Bookability and cancellability come from server flags only — `bookable` / `cancellable`. The
  clock on screen and «the slot has started» come from the `X-Server-Time` header, not from the
  browser clock (REG-QUEUE-2 §1.2).
- Refusal texts come from `state-map.md` §4 by `Error.code`, not from the server `message`.
- Contract changed → `npm run gen` → `npm run typecheck` tells you what to fix.
