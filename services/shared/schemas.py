"""
Shared Pydantic schemas for all inter-module contracts.
Every payload crossing a module boundary must be validated against these models.
"""
from __future__ import annotations

from datetime import datetime
from enum import Enum
from typing import Any, Optional
from uuid import UUID

from pydantic import BaseModel, Field, field_validator


# ---------------------------------------------------------------------------
# Enumerations
# ---------------------------------------------------------------------------

class VerdictLabel(str, Enum):
    GO = "GO"
    PIVOT = "PIVOT"
    NO_GO = "NO-GO"
    INSUFFICIENT_EVIDENCE = "INSUFFICIENT EVIDENCE"


class TrendLabel(str, Enum):
    RISING = "rising"
    FLAT = "flat"
    SATURATED = "saturated"


class GoalPreset(str, Enum):
    STARTUP = "Startup"
    PORTFOLIO = "Portfolio"
    COURSE_PROJECT = "Course project"


# ---------------------------------------------------------------------------
# M2 — Student Profile
# ---------------------------------------------------------------------------

class StudentProfile(BaseModel):
    user_id: UUID
    skills: list[str] = Field(default_factory=list)
    hours_per_week: float = Field(ge=0)
    weeks_available: int = Field(ge=0)
    team_size: int = Field(ge=1)
    compute: str = ""
    goal: GoalPreset = GoalPreset.PORTFOLIO
    profile_version: int = Field(ge=1)


# ---------------------------------------------------------------------------
# M6 / M6i — IdeaCard (Knowledge Base unit)
# ---------------------------------------------------------------------------

class EvidenceItem(BaseModel):
    card_id: str
    source: str
    url: str
    published_at: Optional[datetime] = None
    niche: str = ""
    problem: str = ""
    features: list[str] = Field(default_factory=list)
    complaints: list[str] = Field(default_factory=list)
    content_hash: str


# ---------------------------------------------------------------------------
# M9 / M10 — DimensionScore
# ---------------------------------------------------------------------------

class DimensionScore(BaseModel):
    dimension: str
    score: float = Field(ge=0, le=5)
    confidence: float = Field(ge=0, le=1)
    evidence_ids: list[str] = Field(default_factory=list)
    rationale: str = ""
    rubric_version: str


# ---------------------------------------------------------------------------
# M11 — Verdict I/O
# ---------------------------------------------------------------------------

class HardGateResult(BaseModel):
    gate: str
    passed: bool
    reason: Optional[str] = None


class WhatIfSuggestion(BaseModel):
    dimension: str
    current_score: float
    target_score: float
    delta: float
    new_verdict: VerdictLabel


class SensitivityFlip(BaseModel):
    perturbation: str
    old_verdict: VerdictLabel
    new_verdict: VerdictLabel


class VerdictInput(BaseModel):
    idea_id: str
    profile: StudentProfile
    scores: list[DimensionScore]
    rubric_version: str
    profile_version: int


class VerdictOutput(BaseModel):
    idea_id: str
    verdict: VerdictLabel
    weighted_score: float
    confidence: float
    borderline: bool
    hard_gate_results: list[HardGateResult]
    sensitivity_flips: list[SensitivityFlip] = Field(default_factory=list)
    what_if_suggestions: list[WhatIfSuggestion] = Field(default_factory=list)
    cache_hit: bool = False
    profile_version: int
    rubric_version: str


# ---------------------------------------------------------------------------
# M13 — Agent Trace Event
# ---------------------------------------------------------------------------

class TraceRecord(BaseModel):
    run_id: str
    module: str
    agent: str
    tool: Optional[str] = None
    cost_usd: float = Field(ge=0, default=0.0)
    latency_ms: int = Field(ge=0, default=0)
    rubric_version: str = ""
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    payload: Optional[dict[str, Any]] = None


# ---------------------------------------------------------------------------
# M5 — Fetch Request / Response
# ---------------------------------------------------------------------------

class FetchRequest(BaseModel):
    url: str
    method: str = "GET"
    headers: dict[str, str] = Field(default_factory=dict)
    body: Optional[str] = None
    timeout_seconds: int = Field(ge=1, le=60, default=10)


class FetchResponse(BaseModel):
    url: str
    status_code: int
    body: str
    cached: bool = False
    fetched_at: datetime = Field(default_factory=datetime.utcnow)


# ---------------------------------------------------------------------------
# M6 — Search Request / Response
# ---------------------------------------------------------------------------

class SearchRequest(BaseModel):
    query: str
    top_k: int = Field(ge=1, le=100, default=10)
    filters: dict[str, Any] = Field(default_factory=dict)


class SearchResponse(BaseModel):
    query: str
    results: list[EvidenceItem]
    total_found: int


# ---------------------------------------------------------------------------
# M12 — Guardrail Check
# ---------------------------------------------------------------------------

class GuardrailRequest(BaseModel):
    run_id: str
    claim: str
    evidence_ids: list[str]
    context: str = ""


class GuardrailResponse(BaseModel):
    approved: bool
    reason: Optional[str] = None
    flagged_patterns: list[str] = Field(default_factory=list)
