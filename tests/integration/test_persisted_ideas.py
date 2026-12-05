import asyncio
from datetime import UTC, datetime
from uuid import UUID, uuid4

import httpx
import pytest

from services.m2_backend.repositories.sql import SqlRepository
from services.m2_backend.services.backend import BackendService
from services.m11_verdict.engine import compute_verdict
from services.shared.schemas import (
    DIMENSION_NAMES,
    ChallengeRequest,
    DimensionScore,
    EvidenceItem,
    VerdictInput,
    WhatIfRequest,
    WorkflowIdea,
    WorkflowResult,
)


def test_saved_ideas_survive_repository_restart_and_are_private(tmp_path, monkeypatch):
    url = f"sqlite:///{(tmp_path / 'ideas.sqlite').as_posix()}"
    monkeypatch.setenv("DATABASE_URL", url)
    service = BackendService(secret="test")
    owner = service.register("owner@example.test", "password123")
    other = service.register("other@example.test", "password123")
    profile = service.profile(owner.user_id)
    from services.shared.schemas import WorkflowRequest

    run = service.start_run(
        owner.user_id, "validate", WorkflowRequest(profile=profile, idea="An idea")
    )
    idea_id = str(uuid4())
    scores = [
        DimensionScore(
            dimension=name,
            score=3,
            confidence=0.8,
            evidence_ids=[],
            reason="Assessment",
            rubric_version="v1",
        )
        for name in DIMENSION_NAMES
    ]
    verdict = compute_verdict(
        VerdictInput(
            idea_id=idea_id,
            run_id=run.run_id,
            profile=profile,
            scores=scores,
            rubric_version="v1",
            profile_version=1,
        )
    )
    service.repository.save_results(
        run,
        WorkflowResult(
            ideas=[WorkflowIdea(title="Idea", summary="Summary", verdict=verdict)]
        ),
        profile,
    )
    restarted = BackendService(SqlRepository(url), secret="test")
    assert restarted.authenticate(owner.token) == owner.user_id
    assert restarted.repository.ideas(owner.user_id)[0].idea_id == idea_id
    assert (
        restarted.repository.history(owner.user_id, UUID(idea_id)).versions[0].verdict
        == verdict
    )
    assert restarted.repository.ideas(other.user_id) == []
    with pytest.raises(LookupError):
        restarted.repository.history(other.user_id, UUID(idea_id))

    # Exercise the real gateway against the reopened database, including a
    # second account attempting to read or revise the owner's saved idea.
    from fastapi.testclient import TestClient

    from services.m1_gateway import routes
    from services.m1_gateway.main import app

    monkeypatch.setattr(routes, "service", restarted)
    monkeypatch.setattr(routes, "limiter", routes.RateLimiter())
    client = TestClient(app)
    owner_headers = {"Authorization": f"Bearer {owner.token}"}
    other_headers = {"Authorization": f"Bearer {other.token}"}
    assert (
        client.get(f"/ideas/{idea_id}/versions", headers=owner_headers).status_code
        == 200
    )
    assert (
        client.get(f"/ideas/{idea_id}/versions", headers=other_headers).status_code
        == 404
    )
    assert (
        client.post(
            f"/ideas/{idea_id}/whatif",
            headers=other_headers,
            json={"base_version": 1, "dimension": "risk", "new_score": 4},
        ).status_code
        == 404
    )
    assert client.get(f"/ideas/{idea_id}/versions").status_code == 401


def test_revision_journey_preserves_history_and_checks_evidence(tmp_path, monkeypatch):
    from services.m2_backend.repositories.sql import VersionConflict
    from services.m11_verdict.main import app
    from services.shared.schemas import WorkflowRequest

    service = BackendService(
        SqlRepository(f"sqlite:///{(tmp_path / 'revisions.sqlite').as_posix()}")
    )
    user = service.register("revision@example.test", "password123")
    profile = service.profile(user.user_id)
    run = service.start_run(
        user.user_id, "validate", WorkflowRequest(profile=profile, idea="An idea")
    )
    evidence = EvidenceItem(
        evidence_id="e1",
        card_id="c1",
        quote="The cost is high.",
        source="source",
        url="https://example.org",
        retrieved_at=datetime.now(UTC),
    )
    scores = [
        DimensionScore(
            dimension=name,
            score=3,
            confidence=0.8,
            evidence_ids=["e1"],
            reason="Assessment",
            rubric_version="v1",
        )
        for name in DIMENSION_NAMES
    ]
    idea_id = uuid4()
    verdict = compute_verdict(
        VerdictInput(
            idea_id=str(idea_id),
            run_id=run.run_id,
            profile=profile,
            scores=scores,
            rubric_version="v1",
            profile_version=1,
        )
    )
    service.repository.save_results(
        run,
        WorkflowResult(
            ideas=[WorkflowIdea(title="Idea", summary="Summary", verdict=verdict)],
            evidence=[evidence],
        ),
        profile,
    )
    client = httpx.AsyncClient
    monkeypatch.setattr(
        httpx,
        "AsyncClient",
        lambda **kwargs: client(transport=httpx.ASGITransport(app=app), **kwargs),
    )
    monkeypatch.setenv("M11_URL", "http://m11")
    first = WhatIfRequest(base_version=1, dimension="risk", new_score=4)
    assert asyncio.run(service.revise(user.user_id, idea_id, first)).version == 2
    with pytest.raises(VersionConflict):
        asyncio.run(service.revise(user.user_id, idea_id, first))
    invalid = ChallengeRequest(
        base_version=2, dimension="risk", claim="Unrelated claim", evidence_ids=["e1"]
    )
    with pytest.raises(ValueError):
        asyncio.run(service.revise(user.user_id, idea_id, invalid))
    valid = ChallengeRequest(
        base_version=2, dimension="risk", claim="cost is high", evidence_ids=["e1"]
    )
    assert asyncio.run(service.revise(user.user_id, idea_id, valid)).version == 3
    versions = service.repository.history(user.user_id, idea_id).versions
    assert [v.version for v in versions] == [1, 2, 3]
    assert (
        next(s.score for s in versions[0].verdict.scores if s.dimension == "risk") == 3
    )
    assert (
        next(s.score for s in versions[2].verdict.scores if s.dimension == "risk")
        == 3.5
    )
