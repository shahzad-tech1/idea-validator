"""Deterministic M11 verdict engine; it never calls an LLM."""

from __future__ import annotations

from copy import deepcopy

from services.shared.schemas import (
    DIMENSION_NAMES,
    DimensionScore,
    HardGateResult,
    SensitivityFlip,
    SensitivitySummary,
    StabilityLabel,
    StudentProfile,
    VerdictInput,
    VerdictLabel,
    VerdictOutput,
    WhatIfSuggestion,
)

from .config import VerdictConfig, WeightPreset, get_config


DIMENSIONS = list(DIMENSION_NAMES)


def _get_weights(profile: StudentProfile, cfg: VerdictConfig) -> dict[str, float]:
    preset: WeightPreset = cfg.presets.get(
        profile.goal.value, cfg.presets["portfolio"]
    )
    return {
        "demand_pain": preset.demand_pain,
        "competition": preset.competition,
        "differentiation": preset.differentiation,
        "feasibility": preset.feasibility,
        "risk": preset.risk,
        "learning": preset.learning,
    }


def _scores_by_dim(scores: list[DimensionScore]) -> dict[str, DimensionScore]:
    return {score.dimension: score for score in scores}


def _weighted_score(
    scores: list[DimensionScore], weights: dict[str, float]
) -> float:
    """Compute a 0-100 score from six 0-5 dimension scores."""
    score_map = _scores_by_dim(scores)
    total_weight = sum(weights.values())
    if not total_weight:
        return 0.0
    numerator = sum(
        weights[dimension] * score_map[dimension].score
        for dimension in DIMENSIONS
        if dimension in score_map
    )
    return (numerator / 5.0) * (100.0 / total_weight)


def _confidence(scores: list[DimensionScore], cfg: VerdictConfig) -> float:
    """Apply the Guide confidence formula using unique evidence IDs."""
    if not scores:
        return 0.0
    mean_confidence = sum(score.confidence for score in scores) / len(scores)
    source_count = len(
        {evidence_id for score in scores for evidence_id in score.evidence_ids}
    )
    source_ratio = min(1.0, source_count / cfg.min_sources)
    return 0.7 * mean_confidence + 0.3 * source_ratio


def _classify(weighted: float, confidence: float, cfg: VerdictConfig) -> VerdictLabel:
    if confidence < cfg.confidence_threshold:
        return VerdictLabel.INSUFFICIENT_EVIDENCE
    if weighted >= cfg.t_go:
        return VerdictLabel.GO
    if weighted >= cfg.t_no:
        return VerdictLabel.PIVOT
    return VerdictLabel.NO_GO


def _gate_evidence(
    scores: list[DimensionScore], cfg: VerdictConfig
) -> HardGateResult:
    evidence_count = len(
        {evidence_id for score in scores for evidence_id in score.evidence_ids}
    )
    passed = evidence_count >= cfg.min_evidence_sources
    return HardGateResult(
        gate="Evidence",
        passed=passed,
        reason=(
            None
            if passed
            else f"Only {evidence_count} evidence sources "
            f"(need >= {cfg.min_evidence_sources})"
        ),
    )


def _gate_feasibility(
    scores: list[DimensionScore], profile: StudentProfile
) -> HardGateResult:
    score = _scores_by_dim(scores).get("feasibility")
    if score is None:
        return HardGateResult(
            gate="Feasibility", passed=False, reason="Feasibility score missing"
        )
    estimated_hours = score.features.get("estimated_hours")
    available_hours = profile.hours_per_week * profile.weeks_available
    if isinstance(estimated_hours, (int, float)) and estimated_hours > available_hours:
        return HardGateResult(
            gate="Feasibility",
            passed=False,
            reason=(
                f"Estimated effort ({estimated_hours:g}h) exceeds "
                f"available hours ({available_hours:g}h)"
            ),
        )
    passed = score.score >= 1.0
    return HardGateResult(
        gate="Feasibility",
        passed=passed,
        reason=(
            None
            if passed
            else "Estimated effort exceeds the student's available hours"
        ),
    )


def _gate_risk(scores: list[DimensionScore]) -> HardGateResult:
    score = _scores_by_dim(scores).get("risk")
    if score is None:
        return HardGateResult(gate="Risk", passed=False, reason="Risk score missing")
    if score.features.get("legal_safety_blocker") is True:
        return HardGateResult(
            gate="Risk", passed=False, reason="Legal or safety blocker detected"
        )
    passed = score.score >= 1.0
    return HardGateResult(
        gate="Risk",
        passed=passed,
        reason=None if passed else "Risk score is below the minimum threshold; review required",
    )


def _gate_duplicate(scores: list[DimensionScore]) -> HardGateResult:
    score_map = _scores_by_dim(scores)
    competition = score_map.get("competition")
    differentiation = score_map.get("differentiation")
    if competition is None:
        return HardGateResult(
            gate="Duplicate", passed=False, reason="Competition score missing"
        )
    duplicate = competition.features.get("duplicate_product") is True
    passed = competition.score >= 1.0 or (
        differentiation is not None and differentiation.score >= 3.0
    )
    if duplicate:
        passed = differentiation is not None and differentiation.score >= 3.0
    return HardGateResult(
        gate="Duplicate",
        passed=passed,
        reason=(
            None
            if passed
            else "Existing product has the same core features without "
            "sufficient differentiation"
        ),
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
    return all(gate.passed for gate in gates), gates


def _floor_breach(scores: list[DimensionScore], cfg: VerdictConfig) -> str | None:
    score_map = _scores_by_dim(scores)
    for dimension in DIMENSIONS[: cfg.floor_dimensions]:
        score = score_map.get(dimension)
        if score is not None and score.score < cfg.floor:
            return f"{dimension} score {score.score} < floor {cfg.floor}"
    return None


def _perturb_weights(
    weights: dict[str, float], target: str, percentage: float
) -> dict[str, float]:
    adjusted = dict(weights)
    delta = adjusted[target] * percentage
    adjusted[target] += delta
    other_total = sum(value for key, value in weights.items() if key != target)
    if other_total:
        for key, value in weights.items():
            if key != target:
                adjusted[key] -= delta * value / other_total
    return adjusted


def _sensitivity_analysis(
    scores: list[DimensionScore],
    weights: dict[str, float],
    base_verdict: VerdictLabel,
    cfg: VerdictConfig,
) -> list[SensitivityFlip]:
    flips: list[SensitivityFlip] = []
    for dimension in weights:
        for sign in (1, -1):
            adjusted = _perturb_weights(
                weights, dimension, sign * cfg.sensitivity_weight_pct
            )
            verdict = _classify(
                _weighted_score(scores, adjusted), _confidence(scores, cfg), cfg
            )
            if verdict != base_verdict:
                flips.append(
                    SensitivityFlip(
                        perturbation=(
                            f"{dimension} weight "
                            f"{'+' if sign > 0 else ''}"
                            f"{sign * cfg.sensitivity_weight_pct * 100:.0f}%"
                        ),
                        old_verdict=base_verdict,
                        new_verdict=verdict,
                    )
                )

    if scores:
        least_confident = min(scores, key=lambda score: score.confidence)
        for sign in (1, -1):
            adjusted_scores = deepcopy(scores)
            for score in adjusted_scores:
                if score.dimension == least_confident.dimension:
                    score.score = max(
                        0.0,
                        min(
                            5.0,
                            score.score + sign * cfg.sensitivity_score_delta,
                        ),
                    )
            verdict = _classify(
                _weighted_score(adjusted_scores, weights),
                _confidence(adjusted_scores, cfg),
                cfg,
            )
            if verdict != base_verdict:
                flips.append(
                    SensitivityFlip(
                        perturbation=(
                            f"{least_confident.dimension} score "
                            f"{'+' if sign > 0 else ''}"
                            f"{sign * cfg.sensitivity_score_delta:.0f}"
                        ),
                        old_verdict=base_verdict,
                        new_verdict=verdict,
                    )
                )
    return flips


def _what_if_suggestions(
    scores: list[DimensionScore],
    weights: dict[str, float],
    base_verdict: VerdictLabel,
    cfg: VerdictConfig,
) -> list[WhatIfSuggestion]:
    if base_verdict == VerdictLabel.GO:
        return []

    current_score = _weighted_score(scores, weights)
    score_map = _scores_by_dim(scores)
    suggestions: list[WhatIfSuggestion] = []
    for dimension in DIMENSIONS:
        score = score_map.get(dimension)
        weight = weights.get(dimension, 0)
        if score is None or weight == 0 or score.score >= 5:
            continue
        gap = cfg.t_go - current_score
        required_delta = gap * sum(weights.values()) * 5 / (weight * 100)
        new_score = min(5.0, score.score + max(0.0, required_delta))
        if new_score <= score.score:
            continue
        candidate = deepcopy(scores)
        for candidate_score in candidate:
            if candidate_score.dimension == dimension:
                candidate_score.score = new_score
        new_verdict = _classify(
            _weighted_score(candidate, weights), _confidence(candidate, cfg), cfg
        )
        suggestions.append(
            WhatIfSuggestion(
                change=f"Raise {dimension} from {score.score:.1f} to {new_score:.1f}",
                dimension=dimension,
                current_score=score.score,
                new_score=round(new_score, 2),
                new_verdict=new_verdict,
            )
        )
    suggestions.sort(key=lambda suggestion: suggestion.new_score - suggestion.current_score)
    return suggestions[:3]


def _make_output(
    payload: VerdictInput,
    profile: StudentProfile,
    scores: list[DimensionScore],
    cfg: VerdictConfig,
    gates: list[HardGateResult],
    verdict: VerdictLabel,
    weighted: float,
    confidence: float,
    weights: dict[str, float],
    flips: list[SensitivityFlip] | None = None,
    suggestions: list[WhatIfSuggestion] | None = None,
) -> VerdictOutput:
    sensitivity_run = flips is not None
    flips = flips or []
    suggestions = suggestions or []
    return VerdictOutput(
        idea_id=payload.idea_id,
        version=payload.version,
        run_id=payload.run_id,
        verdict=verdict,
        stability=(
            StabilityLabel.BORDERLINE
            if flips
            else StabilityLabel.STABLE
        ),
        score=round(max(0.0, min(100.0, weighted)), 1),
        confidence=round(max(0.0, min(1.0, confidence)), 4),
        gates={
            gate.gate.lower(): "pass" if gate.passed else "fail"
            for gate in gates
        },
        weights=weights,
        thresholds={
            "T_go": cfg.t_go,
            "T_no": cfg.t_no,
            "floor": cfg.floor,
        },
        scores=scores,
        weakest_dimension=min(scores, key=lambda score: score.score).dimension
        if scores
        else None,
        what_would_make_go=suggestions,
        sensitivity=SensitivitySummary(
            runs=len(weights) * 2 + 2 if sensitivity_run else 0,
            flipped=len(flips),
            flips=flips,
        ),
        versions={
            "engine": "m11@v1",
            "rubrics": payload.rubric_version,
            "profile_weights": profile.goal.value,
        },
        hard_gate_results=gates,
        profile_version=payload.profile_version,
        rubric_version=payload.rubric_version,
    )


def compute_verdict(payload: VerdictInput, what_if: bool = False) -> VerdictOutput:
    cfg = get_config()
    scores = payload.scores
    profile = payload.profile
    weights = _get_weights(profile, cfg)

    gates_passed, gates = _run_hard_gates(scores, profile, cfg)
    confidence = _confidence(scores, cfg)
    explicit_blocker = _scores_by_dim(scores)["risk"].features.get(
        "legal_safety_blocker"
    ) is True
    if explicit_blocker:
        return _make_output(
            payload, profile, scores, cfg, gates, VerdictLabel.NO_GO,
            0.0, 0.0, weights
        )
    if not gates_passed:
        failing_gate = next(gate for gate in gates if not gate.passed)
        verdict = (
            VerdictLabel.INSUFFICIENT_EVIDENCE
            if failing_gate.gate == "Evidence" or confidence < cfg.confidence_threshold
            else VerdictLabel.NO_GO
        )
        return _make_output(
            payload, profile, scores, cfg, gates, verdict, 0.0, 0.0, weights
        )

    if confidence < cfg.confidence_threshold:
        return _make_output(
            payload, profile, scores, cfg, gates, VerdictLabel.INSUFFICIENT_EVIDENCE,
            _weighted_score(scores, weights), confidence, weights
        )

    floor_reason = _floor_breach(scores, cfg)
    if floor_reason:
        return _make_output(
            payload, profile, scores, cfg, gates, VerdictLabel.PIVOT,
            _weighted_score(scores, weights), _confidence(scores, cfg), weights
        )

    weighted = _weighted_score(scores, weights)
    verdict = _classify(weighted, confidence, cfg)
    flips = _sensitivity_analysis(scores, weights, verdict, cfg)
    suggestions = (
        _what_if_suggestions(scores, weights, verdict, cfg)
        if what_if or verdict in (VerdictLabel.PIVOT, VerdictLabel.NO_GO)
        else []
    )
    return _make_output(
        payload, profile, scores, cfg, gates, verdict, weighted, confidence,
        weights, flips, suggestions
    )

