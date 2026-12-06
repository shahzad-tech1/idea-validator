"""Inter-module contracts for the Discover/Validate agent stages (M3, M4, M7, M8, M9, M12)."""

from __future__ import annotations

from typing import Literal

from pydantic import Field

from services.shared.schemas import (
    Contract,
    DimensionScore,
    EvidenceItem,
    StudentProfile,
    TrendLabel,
)

LaneName = Literal["demand_pain", "competition_differentiation", "feasibility", "risk"]


class TrendPoint(Contract):
    month: str = Field(pattern=r"^\d{4}-\d{2}$")
    count: int = Field(ge=0)


class Niche(Contract):
    niche_id: str
    name: str
    terms: list[str] = Field(min_length=1)
    evidence_ids: list[str] = Field(min_length=1)
    monthly_counts: list[TrendPoint] = Field(default_factory=list)
    trend: TrendLabel
    trend_basis: str
    gap_features: dict[str, float | int] = Field(default_factory=dict)


class AnalyzeRequest(Contract):
    query: str = Field(min_length=1, max_length=2000)
    evidence: list[EvidenceItem] = Field(max_length=100)


class AnalyzeResponse(Contract):
    niches: list[Niche]
    method: str


class Candidate(Contract):
    candidate_id: str
    title: str = Field(min_length=1, max_length=300)
    summary: str = Field(min_length=1, max_length=4000)
    niche_id: str
    evidence_ids: list[str] = Field(min_length=1)
    revision: int = Field(default=0, ge=0)


class IdeateRequest(Contract):
    query: str = Field(min_length=1, max_length=2000)
    profile: StudentProfile
    niches: list[Niche] = Field(max_length=20)
    evidence: list[EvidenceItem] = Field(max_length=100)
    max_candidates: int = Field(default=5, ge=1, le=5)


class IdeateResponse(Contract):
    candidates: list[Candidate]
    method: str


class DebateClaim(Contract):
    claim_id: str
    candidate_id: str
    role: Literal["gap_analyst", "skeptic", "ideator"]
    kind: Literal["gap", "objection", "rebuttal"]
    round: int = Field(ge=1, le=3)
    text: str = Field(min_length=1, max_length=2000)
    evidence_id: str
    quote: str = Field(min_length=1)
    responds_to: str | None = None


class ReviewRequest(Contract):
    query: str = Field(min_length=1, max_length=2000)
    round: int = Field(ge=1, le=3)
    candidates: list[Candidate] = Field(min_length=1, max_length=5)
    evidence: list[EvidenceItem] = Field(max_length=100)
    prior_claims: list[DebateClaim] = Field(default_factory=list)


class ReviewResponse(Contract):
    claims: list[DebateClaim]
    method: str


class CritiqueRequest(Contract):
    run_id: str
    candidates: list[Candidate] = Field(max_length=5)
    claims: list[DebateClaim] = Field(max_length=200)
    evidence: list[EvidenceItem] = Field(max_length=100)


class ClaimRuling(Contract):
    claim_id: str
    accepted: bool
    reason: str


class CritiqueResponse(Contract):
    rulings: list[ClaimRuling]
    method: str


class ScoreCheckRequest(Contract):
    """M12 critic check of scorer output before M11 sees it."""

    run_id: str
    scores: list[DimensionScore]
    evidence: list[EvidenceItem] = Field(max_length=100)


class ScoreCheckResponse(Contract):
    scores: list[DimensionScore]
    rejected: list[ClaimRuling] = Field(default_factory=list)


class LaneResponse(Contract):
    lane: LaneName
    scores: list[DimensionScore]
    abstained: list[str] = Field(default_factory=list)
    method: str


class BudgetForecast(Contract):
    operation: str
    steps: int = Field(ge=0)
    pages: int = Field(ge=0)
    estimated_tokens: int = Field(ge=0)
    estimated_cost_usd: float = Field(ge=0)
    basis: str


class BudgetRequest(Contract):
    run_id: str
    forecast: BudgetForecast
    approved: bool = False


class BudgetDecision(Contract):
    decision: Literal["allow", "pause", "deny"]
    reason: str
    limits: dict[str, float | int]


class ScoutRequest(Contract):
    query: str = Field(min_length=3, max_length=2000)
    max_pages: int = Field(default=6, ge=1, le=20)


class ScoutResponse(Contract):
    status: Literal["completed", "unavailable"]
    pages_requested: int = Field(ge=0)
    fetched: int = Field(ge=0)
    inserted: int = Field(ge=0)
    queries: list[str] = Field(default_factory=list)


class ClarificationQuestion(Contract):
    question_id: str
    question: str
    reason: str
