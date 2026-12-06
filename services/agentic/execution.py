"""M3 execution pipeline over internal HTTP contracts; M11 alone decides verdicts.

Discover: M6 retrieve -> (budget-gated M4 scouting) -> M7 niches -> M8 Ideator ->
up to three rounds of M8 Gap Analyst/Skeptic/Ideator rebuttal judged by the M12
critic -> M3 elimination -> four parallel M9 lanes (or validated M10) -> M12
score check -> M11.

Validate: clarifying questions (pause for input) -> M6 retrieve -> (budget-gated
M4 scouting) -> four parallel M9 lanes (or validated M10) -> M12 score check -> M11.
"""

from __future__ import annotations

import asyncio
import os
from collections.abc import AsyncIterator
from uuid import uuid4

import httpx

from services.agentic.contracts import (
    AnalyzeResponse,
    BudgetDecision,
    CritiqueResponse,
    IdeateResponse,
    LaneResponse,
    ReviewResponse,
    ScoreCheckResponse,
    ScoutResponse,
)
from services.agentic.debate_state import MAX_ROUNDS, DebateState
from services.agentic.guardrails import inspect_untrusted_text
from services.agentic.lane_scorers import AUTOMATED_RUBRIC_VERSION
from services.agentic.planning import (
    MIN_EVIDENCE,
    clarification_questions,
    forecast_scouting,
    scoring_text,
)
from services.agentic.scorers import LANE_DIMENSIONS
from services.shared.schemas import (
    DIMENSION_NAMES,
    DimensionScore,
    EvidenceItem,
    ScoreResponse,
    SearchResponse,
    VerdictInput,
    VerdictOutput,
    WorkflowIdea,
    WorkflowRequest,
    WorkflowResult,
)

LEGACY_LEXICAL_MODEL = "evidence-rubric-v1"


def service_url(variable: str, default: str) -> str:
    return os.getenv(variable, default).rstrip("/")


URLS = {
    "M4": ("M4_URL", "http://m4-scouts:8003"),
    "M6": ("M6_URL", "http://m6-knowledge-base:8005"),
    "M7": ("M7_URL", "http://m7-analyst:8007"),
    "M8": ("M8_URL", "http://m8-idea-gen:8008"),
    "M9": ("M9_URL", "http://m9-scorers:8009"),
    "M11": ("M11_URL", "http://m11-verdict:8011"),
    "M12": ("M12_URL", "http://m12-guardrails:8012"),
}


def url(module: str, path: str) -> str:
    return service_url(*URLS[module]) + path


def validate_scores(scores: list[DimensionScore], rubric: str, known: set[str]) -> None:
    if len(scores) != len(DIMENSION_NAMES) or {score.dimension for score in scores} != set(DIMENSION_NAMES):
        raise ValueError("Scorer must return each dimension exactly once")
    if any(set(score.evidence_ids) - known for score in scores):
        raise ValueError("Scorer returned unknown evidence IDs")
    if any(score.confidence > 0 and not score.evidence_ids for score in scores):
        raise ValueError("Non-abstaining scores must cite retrieved evidence")
    if any(score.rubric_version != rubric for score in scores):
        raise ValueError("Scorer returned an unexpected rubric version")


class Run:
    """Per-run state: event numbering, HTTP helper and collected limitations."""

    def __init__(self, run_id: str, client: httpx.AsyncClient, step_offset: int = 0):
        self.run_id = run_id
        self.client = client
        self.step = step_offset
        self.limitations: list[str] = []

    def event(self, name: str, agent: str, message: str, **extra: object) -> dict:
        self.step += 1
        return {"event": name, "run_id": self.run_id, "step_id": self.step, "agent": agent,
                "status": "running", "cost_usd": 0.0, "message": message, **extra}

    async def post(self, target: str, body: dict, *, timeout: float = 20, retries: int = 1) -> dict:
        for attempt in range(retries + 1):
            try:
                response = await self.client.post(target, json=body, timeout=timeout)
                response.raise_for_status()
                return response.json()
            except (httpx.TimeoutException, httpx.ConnectError):
                if attempt == retries:
                    raise
                await asyncio.sleep(0.1)
        raise RuntimeError("unreachable")


def _json(items: list) -> list[dict]:
    return [item.model_dump(mode="json") for item in items]


async def retrieve(run: Run, query: str, top_k: int) -> list[EvidenceItem]:
    search = SearchResponse.model_validate(await run.post(
        url("M6", "/search"), {"query": query, "top_k": top_k, "allow_collection": False}))
    evidence = [item for item in search.results if inspect_untrusted_text(item.quote).supported]
    # Repeated quote IDs never increase evidence coverage.
    return list({item.evidence_id: item for item in evidence}.values())


async def score_lanes(run: Run, text: str, request: WorkflowRequest,
                      evidence: list[EvidenceItem]) -> tuple[list[DimensionScore], list[LaneResponse]]:
    """Run the four M9 lanes concurrently; each owns distinct dimensions."""
    body = {"rubric": AUTOMATED_RUBRIC_VERSION,
            "idea": {"text": text, "profile": request.profile.model_dump(mode="json")},
            "evidence": _json(evidence)}
    responses = await asyncio.gather(*(run.post(url("M9", f"/score/lane/{lane}"), body)
                                       for lane in LANE_DIMENSIONS))
    lanes = [LaneResponse.model_validate(response) for response in responses]
    for lane, (name, dimensions) in zip(lanes, LANE_DIMENSIONS.items()):
        if lane.lane != name or [s.dimension for s in lane.scores] != list(dimensions):
            raise ValueError("Lane returned dimensions it does not own")
    return [score for lane in lanes for score in lane.scores], lanes


async def score_candidate(run: Run, title: str, text: str, request: WorkflowRequest,
                          evidence: list[EvidenceItem]) -> AsyncIterator[dict | tuple[list[DimensionScore], str]]:
    known = {item.evidence_id for item in evidence}
    if not evidence:
        yield ([DimensionScore(dimension=name, score=0, confidence=0, evidence_ids=[],
                               reason="Abstained: no retrieved evidence", rubric_version=AUTOMATED_RUBRIC_VERSION)
                for name in DIMENSION_NAMES], AUTOMATED_RUBRIC_VERSION)
        return
    m10_url = os.getenv("M10_URL", "").strip()
    if m10_url:
        m10_rubric = os.getenv("M10_RUBRIC_VERSION", "evidence-rubric-v1")
        yield run.event("scoring", "M10", f"M10 model scoring {title[:100]}")
        try:
            scores = ScoreResponse.model_validate(await run.post(
                m10_url.rstrip("/") + "/score",
                {"rubric": m10_rubric, "idea": {"text": text, "profile": request.profile.model_dump(mode="json")},
                 "evidence": _json(evidence)},
                timeout=min(120, max(1, float(os.getenv("M10_TIMEOUT_SECONDS", "60")))), retries=0)).scores
            validate_scores(scores, m10_rubric, known)
            run.limitations.append(f"M10 was used for {title[:80]!r}; returned abstentions are preserved.")
            yield (scores, m10_rubric)
            return
        except (httpx.HTTPError, ValueError) as exc:
            run.limitations.append(f"M10 unavailable or invalid for {title[:80]!r}; used the M9 lanes "
                                   f"({type(exc).__name__}).")
            yield run.event("scoring_fallback", "M9", "M10 unavailable or invalid; using the four M9 scorer lanes")
    yield run.event("scoring", "M9", f"Four scorer lanes running in parallel for {title[:100]}",
                    lanes=list(LANE_DIMENSIONS))
    scores, lanes = await score_lanes(run, text, request, evidence)
    validate_scores(scores, AUTOMATED_RUBRIC_VERSION, known)
    yield run.event("lanes_scored", "M9", "Scorer lanes returned",
                    lanes=[{"lane": lane.lane, "abstained": lane.abstained,
                            "scores": {s.dimension: s.score for s in lane.scores}} for lane in lanes])
    yield (scores, AUTOMATED_RUBRIC_VERSION)


async def scouting_gate(run: Run, request: WorkflowRequest, query: str,
                        evidence: list[EvidenceItem], top_k: int) -> AsyncIterator[dict | list[EvidenceItem]]:
    """Forecast scouting, ask M12, and pause for approval when required."""
    forecast = forecast_scouting(len(evidence))
    decision = BudgetDecision.model_validate(await run.post(url("M12", "/budget"), {
        "run_id": run.run_id, "forecast": forecast.model_dump(mode="json"),
        "approved": "scouting" in request.approved_operations}))
    yield run.event("budget_forecast", "M12", f"Budget gate: {decision.decision} — {decision.reason}",
                    forecast=forecast.model_dump(mode="json"), decision=decision.decision)
    if decision.decision == "pause":
        yield run.event("awaiting_approval", "M12", "Live scouting needs your approval before it runs.",
                        status="awaiting_approval", operation="scouting", forecast=forecast.model_dump(mode="json"))
        return
    if decision.decision == "deny":
        run.limitations.append(f"Scouting was not run: {decision.reason}.")
        yield evidence
        return
    yield run.event("scouting", "M4", f"Collecting up to {forecast.pages} public pages through M5")
    scouted = ScoutResponse.model_validate(await run.post(
        url("M4", "/scout"), {"query": query, "max_pages": forecast.pages}, timeout=45))
    yield run.event("scouted", "M4", f"Scouting {scouted.status}: {scouted.fetched} fetched, {scouted.inserted} new",
                    fetched=scouted.fetched, inserted=scouted.inserted)
    if scouted.status != "completed":
        run.limitations.append("On-demand scouting was approved but the providers were unavailable.")
    yield await retrieve(run, query, top_k)


async def debate(run: Run, query: str, request: WorkflowRequest,
                 evidence: list[EvidenceItem]) -> AsyncIterator[dict | tuple[list[dict], dict, list[dict]]]:
    evidence_json = _json(evidence)
    yield run.event("analyzing", "M7", "Clustering evidence into niches and trends")
    analysis = AnalyzeResponse.model_validate(await run.post(url("M7", "/analyze"),
                                                             {"query": query, "evidence": evidence_json}))
    niches = _json(analysis.niches)
    yield run.event("niches", "M7", f"{len(niches)} niches identified",
                    niches=[{"name": n["name"], "trend": n["trend"], "items": len(n["evidence_ids"])} for n in niches])
    ideated = IdeateResponse.model_validate(await run.post(url("M8", "/ideate"), {
        "query": query, "profile": request.profile.model_dump(mode="json"),
        "niches": niches, "evidence": evidence_json}))
    yield run.event("ideating", "M8/Ideator", f"{len(ideated.candidates)} candidates proposed",
                    candidates=[c.title for c in ideated.candidates])
    state = DebateState(list(ideated.candidates))
    for round_number in range(1, MAX_ROUNDS + 1):
        if not state.active:
            break
        reviewed = ReviewResponse.model_validate(await run.post(url("M8", "/review"), {
            "query": query, "round": round_number, "candidates": _json(state.active),
            "evidence": evidence_json, "prior_claims": _json(state.claims)}))
        if not reviewed.claims:
            break
        critique = CritiqueResponse.model_validate(await run.post(url("M12", "/critique"), {
            "run_id": run.run_id, "candidates": _json(state.active),
            "claims": _json(reviewed.claims), "evidence": evidence_json}))
        before = set(state.defeated)
        accepted = state.record(round_number, reviewed.claims, critique.rulings)
        rulings = {r.claim_id: r for r in critique.rulings}
        yield run.event(
            "debate_round", "M8/M12",
            f"Round {round_number}: {accepted} of {len(reviewed.claims)} claims accepted by the critic",
            round=round_number,
            claims=[{"role": c.role, "kind": c.kind, "candidate_id": c.candidate_id,
                     "evidence_id": c.evidence_id, "quote": c.quote, "text": c.text,
                     "accepted": rulings[c.claim_id].accepted, "reason": rulings[c.claim_id].reason}
                    for c in reviewed.claims],
            defeated=[{"candidate_id": cid, "reason": state.defeated[cid]} for cid in set(state.defeated) - before])
        if accepted == 0:
            break
    survivors = state.survivors()
    summary = state.summary() | {"method": "M8 deterministic roles + M12 evidence critic",
                                 "survivors": [c.candidate_id for c in survivors],
                                 "candidates": _json(ideated.candidates)}
    yield run.event("debate_complete", "M3", f"{len(survivors)} candidates survived {state.rounds} round(s)",
                    survivors=[c.title for c in survivors])
    yield ([{"title": c.title, "summary": c.summary} for c in survivors], summary, niches)


async def execute_workflow(
    run_id: str, kind: str, request: WorkflowRequest, client: httpx.AsyncClient, *, step_offset: int = 0,
) -> AsyncIterator[dict]:
    query = (request.idea if kind == "validate" else request.niche_wish) or request.niche_wish or " ".join(
        request.profile.interests)
    if not query or not query.strip():
        raise ValueError("An idea or niche is required")
    if not all(inspect_untrusted_text(text).supported for text in [query, *request.clarifications]):
        raise ValueError("Input failed guardrail validation")
    run = Run(run_id, client, step_offset)
    if kind == "validate" and not request.clarifications:
        questions = clarification_questions(query)
        if questions:
            yield run.event("awaiting_input", "M3", "A few details are needed before validation.",
                            status="awaiting_input", questions=_json(questions))
            return
    text = scoring_text(query, request.clarifications)
    top_k = 20
    yield run.event("retrieving", "M6", "Retrieving source-linked evidence")
    evidence = await retrieve(run, text, top_k)
    if len(evidence) < MIN_EVIDENCE:
        gated: list[EvidenceItem] | None = None
        async for gate_item in scouting_gate(run, request, text, evidence, top_k):
            if isinstance(gate_item, list):
                gated = gate_item
            else:
                yield gate_item
        if gated is None:
            return  # paused for approval
        evidence = gated
    known = {item.evidence_id for item in evidence}
    if not evidence:
        run.limitations.append("No relevant KB evidence was retrieved. Add source-linked cards before treating "
                               "this as a validation.")
    candidates = [{"title": query[:120], "summary": text}]
    debate_summary: dict | None = None
    niches: list[dict] = []
    if kind == "discover":
        candidates = []
        if evidence:
            async for debate_item in debate(run, text, request, evidence):
                if isinstance(debate_item, tuple):
                    candidates, debate_summary, niches = debate_item
                else:
                    yield debate_item
        if not candidates:
            run.limitations.append("No candidate survived the evidence debate.")
    run.limitations.append("Debate roles and scorer lanes use deterministic cue and feature checks with "
                           "per-claim citations; they are not human or LLM judgments.")
    ideas = []
    for candidate in candidates:
        title, summary = candidate["title"], candidate["summary"]
        if not inspect_untrusted_text(summary).supported:
            raise ValueError("Invalid generated idea")
        scored: tuple[list[DimensionScore], str] | None = None
        async for score_item in score_candidate(run, title, summary, request, evidence):
            if isinstance(score_item, tuple):
                scored = score_item
            else:
                yield score_item
        if scored is None:
            raise ValueError("Scoring produced no result")
        scores, rubric = scored
        if any(score.model == LEGACY_LEXICAL_MODEL for score in scores):
            # Lexical coverage counts are not business judgements.
            scores = [score.model_copy(update={"evidence_ids": [], "confidence": 0.0,
                      "reason": score.reason + " Decision abstained pending validated scoring."}) for score in scores]
        checked = ScoreCheckResponse.model_validate(await run.post(url("M12", "/check-scores"), {
            "run_id": run_id, "scores": _json(scores), "evidence": _json(evidence)}))
        if [s.dimension for s in checked.scores] != [s.dimension for s in scores]:
            raise ValueError("Critic altered the score set")
        validate_scores(checked.scores, rubric, known)
        yield run.event("critic_scores", "M12", f"Critic checked scores: {len(checked.rejected)} rejected",
                        rejected=_json(checked.rejected))
        payload = VerdictInput(idea_id=str(uuid4()), run_id=run_id, profile=request.profile,
                               profile_version=request.profile.profile_version, rubric_version=rubric,
                               scores=checked.scores)
        yield run.event("verdict", "M11", "Applying deterministic gates and verdict thresholds")
        verdict = VerdictOutput.model_validate(await run.post(url("M11", "/verdict"), payload.model_dump(mode="json")))
        if (verdict.idea_id != payload.idea_id or verdict.run_id != run_id
                or verdict.profile_version != payload.profile_version):
            raise ValueError("Verdict response does not match the current run")
        ideas.append(WorkflowIdea(title=title, summary=summary, verdict=verdict))
    ideas.sort(key=lambda idea: idea.verdict.score, reverse=True)
    result = WorkflowResult(ideas=ideas, evidence=evidence, limitations=run.limitations,
                            niches=niches, debate=debate_summary)
    yield run.event("completed", "M3", "Workflow completed", status="completed", result=result.model_dump(mode="json"))
