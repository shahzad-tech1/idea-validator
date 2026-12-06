"""In-process stand-in for the internal service mesh used by workflow tests.

Each internal path is answered by the same library code the real service
calls, so tests exercise actual agent logic without containers or network.
"""

from __future__ import annotations

import json
from collections.abc import Callable

import httpx
import pytest

from services.agentic.contracts import (
    AnalyzeRequest,
    BudgetRequest,
    CritiqueRequest,
    IdeateRequest,
    ReviewRequest,
    ScoreCheckRequest,
)
from services.agentic.critic import check_scores, critique, decide_budget
from services.agentic.debate_agents import ideate, review
from services.agentic.lane_scorers import score_lane
from services.agentic.niche_analyst import analyze
from services.m11_verdict.engine import compute_verdict
from services.shared.schemas import (
    EvidenceItem,
    StudentProfile,
    VerdictInput,
    WorkflowRequest,
)

TEXTS = [
    "Students find the Python documentation difficult to navigate; searching module examples is a daily frustration.",
    "I keep a spreadsheet of Python documentation links as a workaround because module example search is missing.",
    "Python documentation lacks beginner examples for modules; students would love an example finder that saves time.",
    "Show HN: I built this Python documentation search for module examples over a weekend using the public API.",
    "Existing tools are an alternative for Python documentation, but students say they are slow for module examples.",
    "Python module examples in documentation help students; a problem is that examples are hard to find.",
]


def evidence_items(count: int = len(TEXTS)) -> list[dict]:
    return [
        {
            "evidence_id": f"card-{index}#q",
            "card_id": f"card-{index}",
            "quote": TEXTS[index % len(TEXTS)],
            "source": "hackernews" if index % 2 else "stackoverflow",
            "url": f"https://news.ycombinator.com/item?id={1000 + index}",
            "retrieved_at": "2026-12-04T00:00:00Z",
            "published_at": f"2026-{(index % 9) + 1:02d}-15",
        }
        for index in range(count)
    ]


def profile(**overrides) -> StudentProfile:
    values = {"user_id": "workflow-user", "skills": ["python"], "hours_per_week": 10,
              "weeks_available": 8, "team_size": 1, "interests": ["python", "documentation"],
              "profile_version": 1}
    return StudentProfile(**{**values, **overrides})


VALIDATE_IDEA = "A Python documentation explorer that helps students find module examples"


def request_payload(**overrides) -> WorkflowRequest:
    values = {"profile": profile(), "niche_wish": "Python documentation module examples", "idea": VALIDATE_IDEA}
    return WorkflowRequest(**{**values, **overrides})


Override = Callable[[httpx.Request, dict], httpx.Response | None]


def stack_handler(calls: list, *, evidence: list[dict] | None = None, override: Override | None = None,
                  scout_evidence: list[dict] | None = None):
    """Route internal requests to real agent code; fail closed on unknown paths."""
    state = {"evidence": evidence_items() if evidence is None else evidence}

    def ok(model) -> httpx.Response:
        return httpx.Response(200, json=model.model_dump(mode="json"))

    def handle(request: httpx.Request) -> httpx.Response:
        body = json.loads(request.content)
        path = request.url.path
        calls.append((path, body))
        if override:
            response = override(request, body)
            if response is not None:
                return response
        if path == "/search":
            results = state["evidence"]
            return httpx.Response(200, json={"query": body["query"], "results": results, "total_found": len(results)})
        if path == "/scout":
            if scout_evidence is not None:
                state["evidence"] = scout_evidence
            return httpx.Response(200, json={"status": "completed", "pages_requested": body["max_pages"],
                                             "fetched": len(state["evidence"]), "inserted": len(state["evidence"]),
                                             "queries": [body["query"]]})
        if path == "/analyze":
            return ok(analyze(AnalyzeRequest.model_validate(body)))
        if path == "/ideate":
            return ok(ideate(IdeateRequest.model_validate(body)))
        if path == "/review":
            return ok(review(ReviewRequest.model_validate(body)))
        if path == "/critique":
            return ok(critique(CritiqueRequest.model_validate(body)))
        if path == "/check-scores":
            return ok(check_scores(ScoreCheckRequest.model_validate(body)))
        if path == "/budget":
            return ok(decide_budget(BudgetRequest.model_validate(body)))
        if path.startswith("/score/lane/"):
            idea = body["idea"]
            return ok(score_lane(path.rsplit("/", 1)[1], idea["text"],
                                 StudentProfile.model_validate(idea["profile"]),
                                 [EvidenceItem.model_validate(item) for item in body["evidence"]]))
        if path == "/verdict":
            return httpx.Response(200, json=compute_verdict(VerdictInput.model_validate(body)).model_dump(mode="json"))
        pytest.fail(f"Unexpected internal request: {request.url}")

    return handle
