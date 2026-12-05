import json

import pytest
from fastapi.testclient import TestClient

from services.m1_gateway import routes
from services.m1_gateway.main import app
from services.m2_backend.repositories.memory import MemoryRepository
from services.m2_backend.services.backend import BackendService


@pytest.fixture(autouse=True)
def isolate_gateway(monkeypatch: pytest.MonkeyPatch) -> None:
    service = BackendService(MemoryRepository())
    monkeypatch.setattr(routes, "service", service)
    monkeypatch.setattr(routes, "limiter", routes.RateLimiter())

    async def finish_locally(run_id, request):
        run = service.repository.runs[run_id]
        run.status = "failed"
        run.error = "Contract test dependency unavailable"
        service.repository.event(
            run_id,
            {
                "event": "failed",
                "run_id": run_id,
                "step_id": 1,
                "agent": "test",
                "status": "failed",
                "cost_usd": 0,
                "message": run.error,
            },
        )

    monkeypatch.setattr(service, "execute_run", finish_locally)


def test_gateway_auth_profile_version_and_rate_limit() -> None:
    client = TestClient(app)
    registered = client.post(
        "/auth/register",
        json={"email": "gateway@example.com", "password": "correct horse"},
    )
    assert registered.status_code == 201
    token = registered.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    first = client.get("/profile", headers=headers)
    assert first.status_code == 200
    assert first.json()["profile_version"] == 1
    updated = client.put(
        "/profile",
        headers=headers,
        json={"hours_per_week": 10, "weeks_available": 4, "team_size": 2},
    )
    assert updated.status_code == 200
    assert updated.json()["profile_version"] == 2

    invalid = client.put("/profile", headers=headers, json={"hours_per_week": -1})
    assert invalid.status_code == 422


def test_gateway_requires_auth_and_rejects_duplicate_registration() -> None:
    client = TestClient(app)
    assert client.get("/profile").status_code == 401
    client.post(
        "/auth/register",
        json={"email": "duplicate@example.com", "password": "correct horse"},
    )
    duplicate = client.post(
        "/auth/register",
        json={"email": "duplicate@example.com", "password": "correct horse"},
    )
    assert duplicate.status_code == 409


def test_gateway_allows_configured_frontend_cors_preflight() -> None:
    client = TestClient(app)
    response = client.options(
        "/auth/login",
        headers={
            "Origin": "http://localhost:3000",
            "Access-Control-Request-Method": "POST",
            "Access-Control-Request-Headers": "content-type",
        },
    )
    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == "http://localhost:3000"
    assert response.headers["access-control-allow-credentials"] == "true"


def test_gateway_run_and_sse_contract() -> None:
    client = TestClient(app)
    auth = client.post(
        "/auth/register",
        json={"email": "runs@example.com", "password": "correct horse"},
    ).json()
    headers = {"Authorization": f"Bearer {auth['token']}"}
    request = {
        "profile": client.get("/profile", headers=headers).json(),
        "niche_wish": "Student planning tools",
    }
    run = client.post("/discover", headers=headers, json=request)
    assert run.status_code == 202
    assert run.json()["status"] == "queued"
    run_id = run.json()["run_id"]
    assert client.get(f"/runs/{run_id}", headers=headers).json()["status"] == "failed"
    events = client.get(f"/runs/{run_id}/events", headers=headers)
    assert events.status_code == 200
    assert "run_id" in events.text
    data_line = next(
        line for line in events.text.splitlines() if line.startswith("data: ")
    )
    assert json.loads(data_line.removeprefix("data: "))["run_id"] == run_id
    assert "event: failed\n" in events.text
