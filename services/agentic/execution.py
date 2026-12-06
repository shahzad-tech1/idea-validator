"""M3 execution pipeline over real internal HTTP contracts; M11 owns decisions."""

import asyncio
import os
from collections.abc import AsyncIterator
from uuid import uuid4

import httpx

from services.agentic.guardrails import inspect_untrusted_text
from services.shared.schemas import (
    DIMENSION_NAMES,
    DimensionScore,
    ScoreResponse,
    SearchResponse,
    VerdictInput,
    VerdictOutput,
    WorkflowIdea,
    WorkflowRequest,
    WorkflowResult,
)
from services.workflow_providers import GenerateResponse


def service_url(variable: str, default: str) -> str:
    return os.getenv(variable, default).rstrip("/")


async def execute_workflow(
    run_id: str, kind: str, request: WorkflowRequest, client: httpx.AsyncClient,
) -> AsyncIterator[dict]:
    query = (request.idea if kind == "validate" else request.niche_wish) or request.niche_wish or " ".join(request.profile.interests)
    if not query or not query.strip():
        raise ValueError("An idea or niche is required")
    if not inspect_untrusted_text(query).supported:
        raise ValueError("Input failed guardrail validation")
    step = 0

    def event(name: str, agent: str, message: str, **extra: object) -> dict:
        nonlocal step
        step += 1
        return {"event": name, "run_id": run_id, "step_id": step, "agent": agent,
                "status": "running", "cost_usd": 0.0, "message": message, **extra}

    async def post(url: str, body: dict, *, timeout: float = 20, retries: int = 1) -> dict:
        for attempt in range(retries + 1):
            try:
                response = await client.post(url, json=body, timeout=timeout)
                response.raise_for_status()
                return response.json()
            except (httpx.TimeoutException, httpx.ConnectError):
                if attempt == retries:
                    raise
                await asyncio.sleep(0.1)
        raise RuntimeError("unreachable")

    yield event("retrieving", "M6", "Retrieving source-linked evidence")
    search = SearchResponse.model_validate(await post(
        service_url("M6_URL", "http://m6-knowledge-base:8005") + "/search",
        {"query": query, "top_k": 10},
    ))
    evidence = [item for item in search.results if inspect_untrusted_text(item.quote).supported]
    # Repeated quote IDs never increase evidence coverage.
    evidence = list({item.evidence_id: item for item in evidence}.values())
    known = {item.evidence_id for item in evidence}

    def validate_scores(scores: list[DimensionScore], rubric: str) -> None:
        if len(scores) != len(DIMENSION_NAMES) or {score.dimension for score in scores} != set(DIMENSION_NAMES):
            raise ValueError("Scorer must return each dimension exactly once")
        if any(set(score.evidence_ids) - known for score in scores):
            raise ValueError("Scorer returned unknown evidence IDs")
        if any(score.confidence > 0 and not score.evidence_ids for score in scores):
            raise ValueError("Non-abstaining scores must cite retrieved evidence")
        if any(score.rubric_version != rubric for score in scores):
            raise ValueError("Scorer returned an unexpected rubric version")

    m10_url = os.getenv("M10_URL", "").strip()
    m10_rubric = os.getenv("M10_RUBRIC_VERSION", "evidence-rubric-v1")
    limitations = [
        "M10 is configured; endpoint routing alone does not establish model provenance."
        if m10_url else "Scores use a conservative evidence rubric; M10 is not configured."
    ]
    if not evidence:
        limitations.append("No relevant KB evidence was retrieved. Add source-linked cards before treating this as a validation.")
    candidates = [{"title": query[:120], "summary": query}]
    if kind == "discover" and evidence:
        yield event("generating", "M8", "Generating scoped ideas from retrieved evidence")
        generated = await post(service_url("M8_URL", "http://m8-idea-gen:8008") + "/generate", {
            "query": query, "profile": request.profile.model_dump(mode="json"),
            "evidence": [item.model_dump(mode="json") for item in evidence],
        })
        response = GenerateResponse.model_validate(generated)
        if not response.ideas or len(response.ideas) > 3 or response.rounds < 1 or response.rounds > 3:
            raise ValueError("Invalid debate candidates or round count")
        if len(response.reviews) != len(response.ideas):
            raise ValueError("Each candidate requires a debate review")
        known_evidence = {item.evidence_id: item for item in evidence}
        if len({idea.title for idea in response.ideas}) != len(response.ideas):
            raise ValueError("Duplicate debate candidate")
        for idea, review in zip(response.ideas, response.reviews):
            if (review.title != idea.title or not idea.title.strip() or not idea.summary.strip()
                    or not inspect_untrusted_text(idea.title).supported
                    or not inspect_untrusted_text(idea.summary).supported
                    or set(idea.evidence_ids) - known_evidence.keys()):
                raise ValueError("Invalid candidate or evidence citations")
            for excerpt in review.gaps + review.objections:
                source = known_evidence.get(excerpt.evidence_id)
                if source is None or not excerpt.quote.strip() or excerpt.quote not in source.quote:
                    raise ValueError("Debate excerpt does not match retrieved evidence")
        yield event("debate", "M3/M8", "M8 selected lexical excerpt leads; M3 validated citations and exact text",
                    rounds=response.rounds, reviews=[review.model_dump(mode="json") for review in response.reviews])
        limitations.append("Debate excerpts are lexical leads, not verified claims; objections require human assessment and do not automatically defeat ideas.")
        candidates = [idea.model_dump(mode="json") for idea in response.ideas]
    ideas = []
    for candidate in candidates:
        title, summary = candidate["title"], candidate["summary"]
        if not isinstance(title, str) or not isinstance(summary, str) or not inspect_untrusted_text(summary).supported:
            raise ValueError("Invalid generated idea")
        yield event("scoring", "M10" if m10_url else "M9", f"Scoring {title[:120]}")
        expected_rubric = "evidence-rubric-v1"
        m10_used = False
        if evidence:
            scoring_body = {
                "rubric": "evidence-rubric-v1",
                "idea": {"text": summary, "profile": request.profile.model_dump(mode="json")},
                "evidence": [item.model_dump(mode="json") for item in evidence],
            }
            if m10_url:
                try:
                    scores = ScoreResponse.model_validate(
                        await post(m10_url.rstrip("/") + "/score",
                                   {**scoring_body, "rubric": m10_rubric},
                                   timeout=min(120, max(1, float(os.getenv("M10_TIMEOUT_SECONDS", "60")))), retries=0)
                    ).scores
                    validate_scores(scores, m10_rubric)
                    expected_rubric = m10_rubric
                    m10_used = True
                except (httpx.HTTPError, ValueError) as exc:
                    limitations.append(f"M10 unavailable or invalid for {title[:80]!r}; used the M9 fallback ({type(exc).__name__}).")
                    yield event("scoring_fallback", "M9", "M10 unavailable or invalid; using the deterministic scorer fallback")
                    scores = ScoreResponse.model_validate(await post(
                        service_url("M9_URL", "http://m9-scorers:8009") + "/score", scoring_body,
                    )).scores
            else:
                scores = ScoreResponse.model_validate(await post(
                    service_url("M9_URL", "http://m9-scorers:8009") + "/score", scoring_body,
                )).scores
        else:
            scores = [DimensionScore(dimension=name, score=0, confidence=0, evidence_ids=[],
                                     reason="Abstained: no retrieved evidence", rubric_version="evidence-rubric-v1") for name in DIMENSION_NAMES]
        validate_scores(scores, expected_rubric)
        if m10_used:
            limitations.append(f"M10 was used for {title[:80]!r}; returned abstentions are preserved.")
        # The lexical fallback measures coverage, not six independently validated
        # business judgements. Keep its provisional scores visible but abstain
        # from attaching evidence-backed decision authority to them.
        if any(score.model == "evidence-rubric-v1" for score in scores):
            scores = [score.model_copy(update={"evidence_ids": [], "confidence": 0.0,
                      "reason": score.reason + " Decision abstained pending validated scoring."}) for score in scores]
        payload = VerdictInput(idea_id=str(uuid4()), run_id=run_id, profile=request.profile,
                               profile_version=request.profile.profile_version, rubric_version=expected_rubric, scores=scores)
        yield event("verdict", "M11", "Applying deterministic gates and verdict thresholds")
        verdict = VerdictOutput.model_validate(await post(
            service_url("M11_URL", "http://m11-verdict:8011") + "/verdict", payload.model_dump(mode="json")))
        if verdict.idea_id != payload.idea_id or verdict.run_id != run_id or verdict.profile_version != payload.profile_version:
            raise ValueError("Verdict response does not match the current run")
        ideas.append(WorkflowIdea(title=title, summary=summary, verdict=verdict))
    ideas.sort(key=lambda idea: idea.verdict.score, reverse=True)
    result = WorkflowResult(ideas=ideas, evidence=evidence, limitations=limitations)
    yield event("completed", "M3", "Workflow completed", status="completed", result=result.model_dump(mode="json"))
