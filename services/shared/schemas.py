"""Versioned Pydantic contracts shared by every service boundary."""

from __future__ import annotations

from datetime import date, datetime
from enum import Enum
from typing import Any, Literal
from uuid import UUID

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    field_validator,
    model_serializer,
    model_validator,
)


class Contract(BaseModel):
    """Reject undeclared fields so inter-module JSON stays explicit."""

    model_config = ConfigDict(extra="forbid", validate_assignment=True)


class VerdictLabel(str, Enum):
    GO = "GO"
    PIVOT = "PIVOT"
    NO_GO = "NO-GO"
    INSUFFICIENT_EVIDENCE = "INSUFFICIENT EVIDENCE"


class StabilityLabel(str, Enum):
    STABLE = "STABLE"
    BORDERLINE = "BORDERLINE"


class GoalPreset(str, Enum):
    STARTUP = "startup"
    PORTFOLIO = "portfolio"
    COURSE_PROJECT = "course_project"


class TrendLabel(str, Enum):
    RISING = "rising"
    FLAT = "flat"
    SATURATED = "saturated"


DIMENSION_NAMES = (
    "demand_pain",
    "competition",
    "differentiation",
    "feasibility",
    "risk",
    "learning",
)


class StudentProfile(Contract):
    user_id: str | UUID
    skills: list[str] = Field(default_factory=list)
    hours_per_week: float = Field(ge=0)
    weeks_available: int = Field(ge=0)
    team_size: int = Field(ge=1)
    compute: Literal["laptop", "free_gpu", "paid", "CPU", ""] = ""
    goal: GoalPreset = GoalPreset.PORTFOLIO
    interests: list[str] = Field(default_factory=list)
    profile_version: int = Field(ge=1)


class IdeaCard(Contract):
    id: str
    name: str
    summary: str
    problem: str
    customer: str
    niche_tags: list[str] = Field(default_factory=list)
    stage: str = "unknown"
    funding_usd: float | None = Field(default=None, ge=0)
    source: str
    url: str
    published_at: date | None = None
    fetched_at: date | None = None
    text: str


class EvidenceItem(Contract):
    evidence_id: str
    card_id: str
    quote: str
    source: str
    platform: str | None = None
    url: str
    retrieved_at: datetime
    published_at: date | None = None

    @model_serializer(mode="wrap")
    def _omit_unknown_publication(self, handler):
        # Keep payloads byte-identical to the pre-``published_at`` contract when unknown.
        data = handler(self)
        if isinstance(data, dict) and data.get("published_at") is None:
            data.pop("published_at", None)
        return data


class DimensionScore(Contract):
    dimension: str
    score: float = Field(ge=0, le=5)
    confidence: float = Field(ge=0, le=1)
    evidence_ids: list[str] = Field(default_factory=list)
    features: dict[str, float | int | str | bool] = Field(default_factory=dict)
    reason: str
    rubric_version: str
    model: str | None = None

    @field_validator("dimension")
    @classmethod
    def valid_dimension(cls, value: str) -> str:
        if value not in DIMENSION_NAMES:
            raise ValueError(f"dimension must be one of {DIMENSION_NAMES}")
        return value


class HardGateResult(Contract):
    gate: str
    passed: bool
    reason: str | None = None


class WhatIfSuggestion(Contract):
    change: str
    dimension: str
    current_score: float = Field(ge=0, le=5)
    new_score: float = Field(ge=0, le=5)
    new_verdict: VerdictLabel

    @property
    def target_score(self) -> float:
        """Compatibility accessor for earlier engine callers."""
        return self.new_score

    @property
    def delta(self) -> float:
        return self.new_score - self.current_score


class SensitivityFlip(Contract):
    perturbation: str
    old_verdict: VerdictLabel
    new_verdict: VerdictLabel


class SensitivitySummary(Contract):
    runs: int = Field(ge=0)
    flipped: int = Field(ge=0)
    flips: list[SensitivityFlip] = Field(default_factory=list)


class VerdictInput(Contract):
    idea_id: str
    version: int = Field(default=1, ge=1)
    run_id: str | None = None
    profile: StudentProfile
    scores: list[DimensionScore] = Field(min_length=6)
    rubric_version: str
    profile_version: int = Field(ge=1)

    @model_validator(mode="after")
    def require_all_dimensions(self) -> VerdictInput:
        names = [score.dimension for score in self.scores]
        if len(set(names)) != len(names):
            raise ValueError("scores must contain each dimension at most once")
        missing = set(DIMENSION_NAMES) - set(names)
        if missing:
            raise ValueError(f"scores missing dimensions: {sorted(missing)}")
        return self


class VerdictOutput(Contract):
    idea_id: str
    version: int = Field(default=1, ge=1)
    run_id: str | None = None
    verdict: VerdictLabel
    stability: StabilityLabel
    score: float = Field(ge=0, le=100)
    confidence: float = Field(ge=0, le=1)
    gates: dict[str, Literal["pass", "fail"]] = Field(default_factory=dict)
    weights: dict[str, float] = Field(default_factory=dict)
    thresholds: dict[str, float] = Field(default_factory=dict)
    scores: list[DimensionScore] = Field(default_factory=list)
    weakest_dimension: str | None = None
    what_would_make_go: list[WhatIfSuggestion] = Field(default_factory=list)
    sensitivity: SensitivitySummary = Field(
        default_factory=lambda: SensitivitySummary(runs=0, flipped=0)
    )
    versions: dict[str, str] = Field(default_factory=dict)
    hard_gate_results: list[HardGateResult] = Field(default_factory=list)
    profile_version: int = Field(ge=1)
    rubric_version: str

    @property
    def weighted_score(self) -> float:
        return self.score

    @property
    def borderline(self) -> bool:
        return self.stability == StabilityLabel.BORDERLINE

    @property
    def sensitivity_flips(self) -> list[SensitivityFlip]:
        return self.sensitivity.flips

    @property
    def what_if_suggestions(self) -> list[WhatIfSuggestion]:
        return self.what_would_make_go


class AgentTraceEvent(Contract):
    run_id: str
    step_id: int = Field(ge=0)
    parent_step: int | None = Field(default=None, ge=0)
    agent: str
    kind: Literal["tool_call", "llm_call", "decision"]
    tool: str | None = None
    input: Any = None
    output: Any = None
    tokens_in: int | None = Field(default=None, ge=0)
    tokens_out: int | None = Field(default=None, ge=0)
    cost_usd: float | None = Field(default=None, ge=0)
    latency_ms: int | None = Field(default=None, ge=0)
    retries: int = Field(default=0, ge=0)
    model: str | None = None
    cache_hit: bool = False
    error: str | None = None
    rubric_version: str = "unknown"
    ts: datetime = Field(default_factory=datetime.utcnow)


# Repository code historically imported TraceRecord; keep the explicit Guide
# name as the canonical contract while retaining that import compatibility.
TraceRecord = AgentTraceEvent


class ScoreRequest(Contract):
    rubric: str
    idea: str | dict[str, Any]
    evidence: list[EvidenceItem] = Field(default_factory=list)


class ScoreResponse(Contract):
    scores: list[DimensionScore]
    fallback_used: bool = False


class FetchRequest(Contract):
    url: str
    method: Literal["GET", "POST"] = "GET"
    headers: dict[str, str] = Field(default_factory=dict)
    body: str | None = None
    timeout_seconds: int = Field(ge=1, le=60, default=10)


class FetchResponse(Contract):
    url: str
    status_code: int = Field(ge=100, le=599)
    body: str
    cached: bool = False
    fetched_at: datetime


class SearchRequest(Contract):
    query: str = Field(min_length=1)
    top_k: int = Field(ge=1, le=100, default=10)
    filters: dict[str, Any] = Field(default_factory=dict)
    # M3 disables implicit collection so live scouting passes the budget gate.
    allow_collection: bool = True


class SearchResponse(Contract):
    query: str
    results: list[EvidenceItem]
    total_found: int = Field(ge=0)


class GuardrailRequest(Contract):
    run_id: str
    claim: str = Field(min_length=1)
    evidence_ids: list[str] = Field(default_factory=list)
    context: str = ""


class GuardrailResponse(Contract):
    supported: bool
    reason: str | None = None
    blocked_injection: bool = False
    flagged_patterns: list[str] = Field(default_factory=list)


class AuthCredentials(Contract):
    email: str = Field(min_length=3, max_length=320)
    password: str = Field(min_length=8, max_length=128)


class AuthResponse(Contract):
    user_id: str
    token: str


class ProfileUpdate(Contract):
    skills: list[str] = Field(default_factory=list)
    hours_per_week: float = Field(ge=0)
    weeks_available: int = Field(ge=0)
    team_size: int = Field(ge=1)
    compute: Literal["laptop", "free_gpu", "paid", "CPU", ""] = ""
    goal: GoalPreset = GoalPreset.PORTFOLIO
    interests: list[str] = Field(default_factory=list)


class WorkflowRequest(Contract):
    profile: StudentProfile
    niche_wish: str | None = Field(default=None, max_length=500)
    idea: str | None = Field(default=None, max_length=2000)
    clarifications: list[str] = Field(default_factory=list, max_length=5)
    approved_operations: list[Literal["scouting"]] = Field(default_factory=list, max_length=5)


class WorkflowIdea(Contract):
    title: str
    summary: str
    verdict: VerdictOutput


class WorkflowResult(Contract):
    ideas: list[WorkflowIdea]
    evidence: list[EvidenceItem] = Field(default_factory=list)
    limitations: list[str] = Field(default_factory=list)
    niches: list[dict[str, Any]] = Field(default_factory=list)
    debate: dict[str, Any] | None = None


Dimension = Literal["demand_pain", "competition", "differentiation", "feasibility", "risk", "learning"]


class ChallengeRequest(Contract):
    base_version: int = Field(ge=1)
    dimension: Dimension
    claim: str = Field(min_length=1, max_length=2000)
    evidence_ids: list[str] = Field(min_length=1, max_length=100)


class WhatIfRequest(Contract):
    base_version: int = Field(ge=1)
    dimension: Dimension
    new_score: float = Field(ge=0, le=5)


class ChallengeEvaluation(Contract):
    payload: VerdictInput
    objection: ChallengeRequest
    previous_count: int = Field(ge=0)


class IdeaSummary(Contract):
    idea_id: str
    title: str
    summary: str
    version: int
    label: str | None


class IdeaRevision(Contract):
    version: int
    kind: Literal["discover", "validate", "challenge", "whatif", "legacy"]
    label: str | None
    verdict: VerdictOutput | None
    change: ChallengeRequest | WhatIfRequest | None = None


class IdeaHistory(Contract):
    idea_id: str
    versions: list[IdeaRevision]
    profile: StudentProfile | None
    evidence: list[EvidenceItem]
    limitations: list[str]


class RunResponse(Contract):
    run_id: str
    workflow_type: Literal["discover", "validate"]
    status: Literal["queued", "awaiting_approval", "awaiting_input", "running", "completed", "declined", "failed"]
    profile_version: int
    pending: dict[str, Any] | None = None
    cache_hit: bool = False
    result: WorkflowResult | None = None
    error: str | None = None


class RunDecision(Contract):
    decision: Literal["approve", "decline"]


class RunAnswer(Contract):
    answer: str = Field(min_length=1, max_length=2000)

