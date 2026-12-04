"""M9 scorer lanes with explicit dimension ownership and abstention."""

from __future__ import annotations

from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass

from services.shared.schemas import DIMENSION_NAMES, DimensionScore, EvidenceItem

DRAFT_RUBRIC_VERSION = "rubric-v1-proposed"
DRAFT_MODEL = "human-assessed-draft-rubric-v1"

# Each key names one binary, assessor-reviewed check in the draft rubric.
DRAFT_CHECKS: dict[str, tuple[str, ...]] = {
    "demand_pain": ("target_reports_problem", "weekly_problem", "two_users_report",
                    "workaround_spend", "user_commitment"),
    "competition": ("two_alternatives_assessed", "at_most_two_alternatives", "no_complete_alternative",
                    "no_exclusive_barrier", "users_dissatisfied"),
    "differentiation": ("unmet_need", "feature_addresses_need", "user_values_benefit",
                        "better_than_alternative", "repeatable_demonstration"),
    "feasibility": ("fits_hours", "skills_available", "compute_available", "dependencies_accessible",
                    "prototype_within_constraints"),
    "risk": ("no_legal_concern", "no_privacy_concern", "no_safety_concern", "no_platform_concern",
             "dependencies_reviewed"),
    "learning": ("one_desired_skill", "two_desired_skills", "artifact_produced", "artifact_shareable",
                 "evaluation_documented"),
}

# A true antecedent and false consequent are logically inconsistent.
_IMPLICATIONS = {
    "demand_pain": (("two_users_report", "target_reports_problem"),),
    "learning": (("two_desired_skills", "one_desired_skill"),),
}

LANE_DIMENSIONS: dict[str, tuple[str, ...]] = {
    "demand_pain": ("demand_pain",),
    "competition_differentiation": ("competition", "differentiation"),
    "feasibility": ("feasibility", "learning"),
    "risk": ("risk",),
}


@dataclass(frozen=True)
class LaneResult:
    lane: str
    scores: tuple[DimensionScore, ...]
    abstained: bool = False
    reason: str | None = None


Scorer = Callable[[str, list[str], str], list[DimensionScore]]


@dataclass(frozen=True)
class DraftObservation:
    """A human-reviewed check and the evidence claimed to support its outcome."""

    dimension: str
    check: str
    supported: bool
    evidence_id: str
    excerpt: str
    rationale: str


def score_draft(
    evidence: list[EvidenceItem],
    observations: list[DraftObservation],
    *,
    opt_in: bool = False,
    rubric_version: str = DRAFT_RUBRIC_VERSION,
) -> tuple[LaneResult, ...]:
    """Score dimensions with at least three assessed evidence-linked checks.

    Opt-in permits draft experimentation, and is not rubric or decision approval.
    Missing dimensions abstain; evidence provenance and judgment validity require review.
    """
    if opt_in is not True:
        raise ValueError("explicit opt-in is required for the proposed draft rubric")
    if rubric_version != DRAFT_RUBRIC_VERSION:
        raise ValueError("unsupported draft rubric version")
    by_id: dict[str, EvidenceItem] = {}
    for item in evidence:
        if not item.evidence_id.strip() or not item.quote.strip() or item.evidence_id in by_id:
            raise ValueError("evidence IDs and quotes must be non-empty and IDs unique")
        by_id[item.evidence_id] = item
    grouped: dict[str, dict[str, DraftObservation]] = {name: {} for name in DIMENSION_NAMES}
    for observation in observations:
        if observation.dimension not in grouped:
            raise ValueError("unknown observation dimension")
        if observation.check not in DRAFT_CHECKS[observation.dimension]:
            raise ValueError("unknown check for dimension")
        if observation.check in grouped[observation.dimension]:
            raise ValueError("duplicate observation for dimension and check")
        if type(observation.supported) is not bool:
            raise ValueError("check outcome must be a boolean")
        if observation.evidence_id not in by_id:
            raise ValueError("observation cites unknown evidence")
        if not observation.excerpt.strip() or observation.excerpt not in by_id[observation.evidence_id].quote:
            raise ValueError("observation excerpt must exactly match supplied evidence")
        if not observation.rationale.strip():
            raise ValueError("observation rationale is required")
        grouped[observation.dimension][observation.check] = observation

    for dimension, implications in _IMPLICATIONS.items():
        checks = grouped[dimension]
        for antecedent, consequent in implications:
            if (antecedent in checks and consequent in checks
                    and checks[antecedent].supported and not checks[consequent].supported):
                raise ValueError(f"inconsistent observations: {antecedent} implies {consequent}")

    results = []
    for lane, dimensions in LANE_DIMENSIONS.items():
        scores = []
        missing = []
        for dimension in dimensions:
            checks = grouped[dimension]
            absent = [check for check in DRAFT_CHECKS[dimension] if check not in checks]
            if len(checks) < 3:
                missing.append(f"{dimension} ({', '.join(absent)})")
                continue
            items = [checks[check] for check in DRAFT_CHECKS[dimension] if check in checks]
            supported_count = sum(item.supported for item in items)
            scores.append(DimensionScore(
                dimension=dimension,
                score=min(len(items), (10 * supported_count + len(items)) // (2 * len(items))),
                confidence=0.6 if len(items) == 5 else 0.4,
                evidence_ids=sorted({item.evidence_id for item in items}),
                features={"supported_check_count": supported_count, "assessed_check_count": len(items),
                          **{f"check_{i}": ("supported" if checks[key].supported else "contradicted")
                             if key in checks else "unknown"
                             for i, key in enumerate(DRAFT_CHECKS[dimension], 1)}},
                reason="Draft human-assessed checks: " + " | ".join(
                    f"{item.check}={item.supported} [{item.evidence_id}]: {item.rationale}" for item in items
                ),
                rubric_version=DRAFT_RUBRIC_VERSION,
                model=DRAFT_MODEL,
            ))
        results.append(LaneResult(lane, tuple(scores), bool(missing),
                                  "missing assessed evidence: " + ", ".join(missing) if missing else None))
    return tuple(results)


def score_lanes(
    idea: str,
    evidence_ids: list[str],
    rubric_version: str,
    scorer: Scorer,
) -> tuple[LaneResult, ...]:
    """Execute four lanes concurrently and preserve deterministic lane order."""

    if not evidence_ids:
        return tuple(LaneResult(lane, (), True, "no evidence IDs retrieved") for lane in LANE_DIMENSIONS)

    def run(lane: str) -> LaneResult:
        scores = tuple(scorer(lane, evidence_ids, rubric_version))
        expected = set(LANE_DIMENSIONS[lane])
        actual = {score.dimension for score in scores}
        if actual != expected or len(scores) != len(expected):
            raise ValueError(f"{lane} returned dimensions {sorted(actual)}, expected {sorted(expected)}")
        if any(not score.evidence_ids or set(score.evidence_ids) - set(evidence_ids)
               or score.rubric_version != rubric_version for score in scores):
            raise ValueError(f"{lane} returned invalid evidence IDs or rubric version")
        return LaneResult(lane, scores)

    with ThreadPoolExecutor(max_workers=4) as executor:
        results = list(executor.map(run, LANE_DIMENSIONS))
    flattened = [score for result in results for score in result.scores]
    if len({score.dimension for score in flattened}) != 6:
        raise ValueError("scorer aggregate must contain each of six dimensions exactly once")
    return tuple(results)
