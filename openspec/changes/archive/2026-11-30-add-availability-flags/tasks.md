# Tasks

## 1. Specification and contract
- [x] 1.1 Delta specs for `windows` and `booking`, with scenarios and § references
- [x] 1.2 `api/openapi.yaml`: `Slot.bookable`, `Slot.blockReason`, `Booking.cancellable`, `Booking.cancelBlockReason`, the `X-Server-Time` header, examples, version 0.2.0
- [x] 1.3 `redocly lint`, `tools/check_refs.py`, `openspec validate --strict`

## 2. Backend
- [x] 2.1 Regenerate models (`backend/scripts/gen.sh`)
- [x] 2.2 Scenario and boundary tests for the flags — red first
- [x] 2.3 Flags and POST decisions — one rules function in `app/rules.py`
- [x] 2.4 Consistency test: the `GET` flag equals the `POST` outcome at the same moment
- [x] 2.5 Mutation `>=` → `>` turns both the flag and `POST` red

## 3. Process
- [x] 3.1 PR per template, green CI, squash-merge
- [x] 3.2 `openspec archive add-availability-flags`
- [ ] 3.3 Frontend: regenerate the client and show `closed` / `active-late` from the flags — a separate task
