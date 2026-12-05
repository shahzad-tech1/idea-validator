"""HTTP-level coverage for the local M1 gateway adapter lifecycle."""

import json

import pytest
from fastapi.testclient import TestClient

from services.m1_gateway import routes
from services.m1_gateway.main import app
from services.m2_backend.repositories.memory import MemoryRepository
from services.m2_backend.services.backend import BackendService


@pytest.fixture()
def gateway(monkeypatch: pytest.MonkeyPatch) -> TestClient:
    service = BackendService(MemoryRepository())
    monkeypatch.setattr(routes, "service", service)
    monkeypatch.setattr(routes, "limiter", routes.RateLimiter())

    async def finish_locally(run_id, request):
        from services.shared.schemas import WorkflowResult

        run = service.repository.runs[run_id]
        run.status = "completed"
        run.result = WorkflowResult(ideas=[])
        service.repository.event(
            run_id,
            {
                "event": "completed",
                "run_id": run_id,
                "step_id": 1,
                "agent": "test",
                "status": "completed",
                "cost_usd": 0,
                "message": "Isolated lifecycle test",
                "result": run.result.model_dump(mode="json"),
            },
        )

    monkeypatch.setattr(service, "execute_run", finish_locally)
    return TestClient(app)


def _auth(client: TestClient, email: str = "lifecycle@example.com") -> dict[str, str]:
    response = client.post(
        "/auth/register", json={"email": email, "password": "correct horse"}
    )
    assert response.status_code == 201
    return {"Authorization": f"Bearer {response.json()['token']}"}


def _workflow_payload(headers: dict[str, str]) -> dict[str, object]:
    profile = routes.service.profile(
        routes.service.authenticate(headers["Authorization"][7:])
    )
    return {
        "profile": profile.model_dump(mode="json"),
        "niche_wish": "privacy-first workflow tools",
    }


def test_terminal_run_rejects_answer_approval_and_has_json_sse(
    gateway: TestClient,
) -> None:
    headers = _auth(gateway)
    run = gateway.post("/validate", headers=headers, json=_workflow_payload(headers))
    assert run.status_code == 202
    assert run.json()["status"] == "queued"
    run_id = run.json()["run_id"]
    assert (
        gateway.get(f"/runs/{run_id}", headers=headers).json()["status"] == "completed"
    )

    answered = gateway.post(
        f"/runs/{run_id}/answer",
        headers=headers,
        json={"answer": "Use a smaller pilot."},
    )
    assert answered.status_code == 409
    assert answered.json()["detail"]["code"] == "run_terminal"
    approved = gateway.post(
        f"/runs/{run_id}/approve", headers=headers, json={"decision": "approve"}
    )
    assert approved.status_code == 409
    assert approved.json()["detail"]["code"] == "approval_not_pending"

    events = gateway.get(f"/runs/{run_id}/events", headers=headers)
    assert events.status_code == 200
    blocks = [block for block in events.text.split("\n\n") if block.strip()]
    names = []
    for block in blocks:
        lines = block.splitlines()
        name = next(
            line.removeprefix("event: ") for line in lines if line.startswith("event: ")
        )
        data = json.loads(
            next(
                line.removeprefix("data: ")
                for line in lines
                if line.startswith("data: ")
            )
        )
        assert data["event"] == name
        assert data["run_id"] == run_id
        names.append(name)
    assert names == ["queued", "completed"]


def test_run_ownership_and_profile_version_are_enforced(gateway: TestClient) -> None:
    owner_headers = _auth(gateway, "owner@example.com")
    other_headers = _auth(gateway, "other@example.com")
    run = gateway.post(
        "/discover", headers=owner_headers, json=_workflow_payload(owner_headers)
    )
    run_id = run.json()["run_id"]

    assert gateway.get(f"/runs/{run_id}", headers=other_headers).status_code == 403
    assert gateway.get("/runs/unknown", headers=owner_headers).status_code == 404

    profile = gateway.get("/profile", headers=owner_headers).json()
    profile.pop("user_id")
    profile.pop("profile_version")
    profile.update({"hours_per_week": 8, "weeks_available": 4, "team_size": 1})
    assert (
        gateway.put("/profile", headers=owner_headers, json=profile).status_code == 200
    )
    assert gateway.get(f"/runs/{run_id}", headers=owner_headers).status_code == 409


def test_workflow_rejects_forged_or_stale_profile(gateway: TestClient) -> None:
    headers = _auth(gateway)
    payload = _workflow_payload(headers)
    payload["profile"]["user_id"] = "someone-else"
    response = gateway.post("/discover", headers=headers, json=payload)
    assert response.status_code == 403
    assert response.json()["detail"]["code"] == "profile_not_owned"

    fresh = _workflow_payload(headers)
    fresh["profile"]["profile_version"] = 99
    response = gateway.post("/validate", headers=headers, json=fresh)
    assert response.status_code == 409
    assert response.json()["detail"]["code"] == "profile_stale"

    canonical = _workflow_payload(headers)
    canonical["profile"]["hours_per_week"] = 99
    run = gateway.post("/validate", headers=headers, json=canonical)
    assert run.status_code == 202
    assert run.json()["profile_version"] == 1


def test_version_routes_validate_payloads_and_comparison_ids(
    gateway: TestClient,
) -> None:
    headers = _auth(gateway)
    assert (
        gateway.post("/ideas/not-a-uuid/challenge", headers=headers).status_code == 422
    )
    assert gateway.post("/ideas/not-a-uuid/whatif", headers=headers).status_code == 422
    assert gateway.get("/compare?idea_ids=a,b", headers=headers).status_code == 422
