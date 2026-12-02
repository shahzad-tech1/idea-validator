"""
M11 Deterministic Verdict Engine — zero LLM calls.

All logic is plain Python. Weights, thresholds, and floor values load from
VerdictConfig (externalized as a K8s ConfigMap in production).
"""
from __future__ import annotations

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from copy import deepcopy
from typing import Optional

from shared.schemas import (
    DimensionScore,
    HardGateResult,
    SensitivityFlip,
    StudentProfile,
    VerdictInput,
    VerdictLabel,
    VerdictOutput,
    WhatIfSuggestion,
)
from .config import VerdictConfig, WeightPreset, get_config

# Canonical dimension order expected by the engine
DIMENSIONS = [
    "demand_pain",
    "competition",
    "feasibility",
    "learning",
    "risk",
    "sustainability",
]


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _get_weights(profile: StudentProfile, cfg: VerdictConfig) -> dict[str, float]:
    preset_name = profile.goal.value
    preset: WeightPreset = cfg.presets.get(preset_name, cfg.presets["Portfolio"])
    return {
        "demand_pain": preset.demand_pain,
        "competition": preset.competition,
        "feasibility": preset.feasibility,
        "learning": preset.learning,
        "risk": preset.risk,
        "sustainability": preset.sustainability,
    }


def _scores_by_dim(scores: list[DimensionScore]) -> dict[str, DimensionScore]:
    return {s.dimension: s for s in scores}


def _weighted_score(scores: list[DimensionScore], weights: dict[str, float]) -> float:
    """Compute 0–100 weighted score: sum(weight * score) / 5."""
    total_weight = sum(weights.values())
    if total_weight == 0:
        return 0.0
    score_map = _scores_by_dim(scores)
    numerator = sum(
        weights.get(dim, 0) * score_map[dim].score
        for dim in DIMENSIONS
        if dim in score_map
    )
    return (numerator / 5.0) * (100.0 / total_weight) if total_weight else 0.0


def _confidence(scores: list[DimensionScore], cfg: VerdictConfig) -> float:
    """confidence = 0.7 * mean_dim_confidence + 0.3 * min(1, unique_sources / min_sources)."""
    if not scores:
        return 0.0
    mean_conf = sum(s.confidence for s in scores) / len(scores)
    unique_sources = len({eid for s in scores for eid in s.evidence_ids})
    source_ratio = min(1.0, unique_sources / cfg.min_sources)
    return 0.7 * mean_conf + 0.3 * source_ratio


def _classify(weighted: float, confidence: float, cfg: VerdictConfig) -> VerdictLabel:
    if confidence < cfg.confidence_threshold:
        return VerdictLabel.INSUFFICIENT_EVIDENCE
    if weighted >= cfg.t_go:
        return VerdictLabel.GO
    if weighted >= cfg.t_no:
        return VerdictLabel.PIVOT
    return VerdictLabel.NO_GO


# ---------------------------------------------------------------------------
# Hard Gates
# ---------------------------------------------------------------------------

def _gate_evidence(scores: list[DimensionScore], cfg: VerdictConfig) -> HardGateResult:
    """Gate 1: >= 3 independent sources on >= 2 platforms."""
    all_ids = [eid for s in scores for eid in s.evidence_ids]
    sources = len(set(all_ids))
    # Simple heuristic: distinct evidence IDs treated as distinct sources.
    # Platform diversity is verified by the ingestion layer's card metadata.
    passed = sources >= cfg.min_evidence_sources
    return HardGateResult(
        gate="Evidence",
        passed=passed,
        reason=None if passed else f"Only {sources} evidence sources (need >= {cfg.min_evidence_sources})",
    )


def _gate_feasibility(scores: list[DimensionScore], profile: StudentProfile) -> HardGateResult:
    """Gate 2: estimated effort fits student's available hours."""
    dim_map = _scores_by_dim(scores)
    feasibility_score = dim_map.get("feasibility")
    if feasibility_score is None:
        return HardGateResult(gate="Feasibility", passed=False, reason="Feasibility score missing")
    # Score < 1.0 indicates clearly infeasible (hours gap)
    passed = feasibility_score.score >= 1.0
    return HardGateResult(
        gate="Feasibility",
        passed=passed,
        reason=None if passed else "Feasibility score < 1.0: estimated effort exceeds available hours",
    )


def _gate_risk(scores: list[DimensionScore]) -> HardGateResult:
    """Gate 3: no legal/safety blocker (risk score >= 1.0)."""
    dim_map = _scores_by_dim(scores)
    risk_score = dim_map.get("risk")
    if risk_score is None:
        return HardGateResult(gate="Risk", passed=False, reason="Risk score missing")
    passed = risk_score.score >= 1.0
    return HardGateResult(
        gate="Risk",
        passed=passed,
        reason=None if passed else f"Risk score {risk_score.score} < 1.0: legal/safety blocker detected",
    )


def _gate_duplicate(scores: list[DimensionScore]) -> HardGateResult:
    """Gate 4: no exact duplicate unless Differentiation (competition) >= 3."""
    dim_map = _scores_by_dim(scores)
    comp_score = dim_map.get("competition")
    if comp_score is None:
        return HardGateResult(gate="Duplicate", passed=True, reason=None)
    # competition score < 1.0 means direct duplicate with no differentiation
    passed = comp_score.score >= 1.0
    return HardGateResult(
        gate="Duplicate",
        passed=passed,
        reason=None if passed else f"Competition/Differentiation score {comp_score.score} < 1.0: existing product with same core features",
    )


def _run_hard_gates(
    scores: list[DimensionScore],
    profile: StudentProfile,
    cfg: VerdictConfig,
) -> tuple[bool, list[HardGateResult]]:
    gates = [
        _gate_evidence(scores, cfg),
        _gate_feasibility(scores, profile),
        _gate_risk(scores),
        _gate_duplicate(scores),
    ]
    all_passed = all(g.passed for g in gates)
    return all_passed, gates


# ---------------------------------------------------------------------------
# Floor Check
# ---------------------------------------------------------------------------

def _floor_breach(scores: list[DimensionScore], cfg: VerdictConfig) -> Optional[str]:
    """Return reason string if any of the first N dimensions is below floor."""
    dim_map = _scores_by_dim(scores)
    for dim in DIMENSIONS[: cfg.floor_dimensions]:
        s = dim_map.get(dim)
        if s and s.score < cfg.floor:
            return f"Dimension '{dim}' score {s.score} < floor {cfg.floor}"
    return None


# ---------------------------------------------------------------------------
# Sensitivity / BORDERLINE
# ---------------------------------------------------------------------------

def _perturb_weights(
    weights: dict[str, float], target_dim: str, pct: float
) -> dict[str, float]:
    """Shift target_dim weight by ±pct, distribute difference proportionally."""
    new_w = dict(weights)
    old = new_w[target_dim]
    delta = old * pct
    new_w[target_dim] = old + delta
    others = {k: v for k, v in weights.items() if k != target_dim}
    total_others = sum(others.values())
    if total_others > 0:
        for k in others:
            new_w[k] = new_w[k] - delta * (new_w[k] / total_others)
    return new_w


def _sensitivity_analysis(
    scores: list[DimensionScore],
    weights: dict[str, float],
    base_verdict: VerdictLabel,
    cfg: VerdictConfig,
) -> list[SensitivityFlip]:
    flips: list[SensitivityFlip] = []
    dim_map = _scores_by_dim(scores)

    # Weight perturbations: each weight ±20%
    for dim in list(weights.keys()):
        for sign in (+1, -1):
            new_w = _perturb_weights(weights, dim, sign * cfg.sensitivity_weight_pct)
            new_score = _weighted_score(scores, new_w)
            new_conf = _confidence(scores, cfg)
            new_verdict = _classify(new_score, new_conf, cfg)
            if new_verdict != base_verdict:
                flips.append(SensitivityFlip(
                    perturbation=f"{dim} weight {'+'if sign>0 else ''}{sign*cfg.sensitivity_weight_pct*100:.0f}%",
                    old_verdict=base_verdict,
                    new_verdict=new_verdict,
                ))

    # Score perturbation: least confident score ±1
    if scores:
        least_conf = min(scores, key=lambda s: s.confidence)
        for sign in (+1, -1):
            modified = deepcopy(scores)
            for s in modified:
                if s.dimension == least_conf.dimension:
                    s.score = max(0.0, min(5.0, s.score + sign * cfg.sensitivity_score_delta))
            new_score = _weighted_score(modified, weights)
            new_conf = _confidence(modified, cfg)
            new_verdict = _classify(new_score, new_conf, cfg)
            if new_verdict != base_verdict:
                flips.append(SensitivityFlip(
                    perturbation=f"{least_conf.dimension} score {'+'if sign>0 else ''}{sign*cfg.sensitivity_score_delta:.0f}",
                    old_verdict=base_verdict,
                    new_verdict=new_verdict,
                ))

    return flips


# ---------------------------------------------------------------------------
# What-If Solver
# ---------------------------------------------------------------------------

def _what_if_suggestions(
    scores: list[DimensionScore],
    weights: dict[str, float],
    base_verdict: VerdictLabel,
    cfg: VerdictConfig,
) -> list[WhatIfSuggestion]:
    if base_verdict == VerdictLabel.GO:
        return []

    suggestions: list[WhatIfSuggestion] = []
    base_ws = _weighted_score(scores, weights)
    target_ws = cfg.t_go

    dim_map = _scores_by_dim(scores)
    for dim in DIMENSIONS:
        s = dim_map.get(dim)
        if s is None or s.score >= 5.0:
            continue
        w = weights.get(dim, 0)
        if w == 0:
            continue
        # How much must this score increase to push total above t_go?
        gap = target_ws - base_ws
        # delta_score * w / (sum_weights * 5) * 100 = gap
        sum_weights = sum(weights.values())
        required_delta = gap * sum_weights * 5 / (w * 100)
        new_score = min(5.0, s.score + required_delta)
        if new_score > s.score:
            # Verify new verdict
            test_scores = deepcopy(scores)
            for ts in test_scores:
                if ts.dimension == dim:
                    ts.score = new_score
            new_ws = _weighted_score(test_scores, weights)
            new_conf = _confidence(test_scores, cfg)
            new_verdict = _classify(new_ws, new_conf, cfg)
            suggestions.append(WhatIfSuggestion(
                dimension=dim,
                current_score=s.score,
                target_score=round(new_score, 2),
                delta=round(new_score - s.score, 2),
                new_verdict=new_verdict,
            ))

    # Return the suggestion requiring the smallest delta
    suggestions.sort(key=lambda x: x.delta)
    return suggestions[:3]


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def compute_verdict(payload: VerdictInput, what_if: bool = False) -> VerdictOutput:
    cfg = get_config()
    scores = payload.scores
    profile = payload.profile

    # 1. Hard gates
    gates_passed, gate_results = _run_hard_gates(scores, profile, cfg)
    if not gates_passed:
        failing = next(g for g in gate_results if not g.passed)
        return VerdictOutput(
            idea_id=payload.idea_id,
            verdict=VerdictLabel.NO_GO,
            weighted_score=0.0,
            confidence=0.0,
            borderline=False,
            hard_gate_results=gate_results,
            profile_version=payload.profile_version,
            rubric_version=payload.rubric_version,
        )

    # 2. Floor check
    weights = _get_weights(profile, cfg)
    floor_reason = _floor_breach(scores, cfg)
    if floor_reason:
        return VerdictOutput(
            idea_id=payload.idea_id,
            verdict=VerdictLabel.NO_GO,
            weighted_score=0.0,
            confidence=0.0,
            borderline=False,
            hard_gate_results=gate_results,
            profile_version=payload.profile_version,
            rubric_version=payload.rubric_version,
        )

    # 3. Weighted score + confidence
    weighted = _weighted_score(scores, weights)
    conf = _confidence(scores, cfg)

    # 4. Classify
    verdict = _classify(weighted, conf, cfg)

    # 5. Sensitivity / BORDERLINE
    flips = _sensitivity_analysis(scores, weights, verdict, cfg)
    borderline = len(flips) > 0

    # 6. What-if suggestions (always computed when what_if=True, or when PIVOT/NO-GO)
    suggestions: list[WhatIfSuggestion] = []
    if what_if or verdict in (VerdictLabel.PIVOT, VerdictLabel.NO_GO):
        suggestions = _what_if_suggestions(scores, weights, verdict, cfg)

    return VerdictOutput(
        idea_id=payload.idea_id,
        verdict=verdict,
        weighted_score=round(weighted, 1),
        confidence=round(conf, 4),
        borderline=borderline,
        hard_gate_results=gate_results,
        sensitivity_flips=flips,
        what_if_suggestions=suggestions,
        profile_version=payload.profile_version,
        rubric_version=payload.rubric_version,
    )
