"""Contract tests: schemathesis generates requests from api/openapi.yaml and checks that every
application response matches the contract: body schema, a documented status, no 5xx, and 401 rather
than data when X-User-Id is missing.
"""

from __future__ import annotations

import zlib
from pathlib import Path

import pytest
import schemathesis
from conftest import T0
from hypothesis import HealthCheck, settings

from app.clock import FixedClock
from app.db import Store, seed_demo
from app.main import create_app

BACKEND = Path(__file__).resolve().parents[1]
CONTRACT = BACKEND.parent / "api" / "openapi.yaml"

# Requests go as different roles: a teacher, an assistant, a student, a student with a no-show,
# an unknown user. That way the documented 401/403 are checked against the Error schema too.
USERS = ["u-te-1", "u-as-1", "u-st-1", "u-st-4", "nobody"]


@pytest.fixture(scope="module")
def contract_schema(tmp_path_factory):
    store = Store(str(tmp_path_factory.mktemp("contract") / "c.db"))
    seed_demo(store, T0)
    app = create_app(store, FixedClock(T0))
    config = schemathesis.Config.from_path(str(BACKEND / "schemathesis.toml"))
    # The schema comes from the contract file, not from FastAPI: we check the application against
    # the agreement, not against its self-description. Requests go straight into the ASGI app.
    schema = schemathesis.openapi.from_path(CONTRACT, config=config)
    schema.app = app

    @schema.auth()
    class UserHeader:
        def get(self, case, context):
            return "user"

        def set(self, case, data, context):
            key = f"{case.method} {case.path} {case.path_parameters} {case.body}"
            user = USERS[zlib.crc32(key.encode()) % len(USERS)]
            case.headers = {**(case.headers or {}), "X-User-Id": user}

    return schema


schema = schemathesis.pytest.from_fixture("contract_schema")


@schema.parametrize()
@settings(max_examples=60, deadline=None, suppress_health_check=list(HealthCheck))
def test_contract__responses_match_openapi(case):
    case.call_and_validate()
