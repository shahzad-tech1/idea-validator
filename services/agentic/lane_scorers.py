"""M9 scorer lanes: automated rubric-v1 check assessment with per-check citations.

Each lane owns its dimensions (``LANE_DIMENSIONS``) and its own cue sets and
profile features. A check is supported, contradicted or unknown; a dimension
is scored with the rubric-v1 formula ``min(A, floor(5*S/A + 0.5))`` only when at
least three checks are assessed, otherwise it abstains. Assessments are
automated cue/feature checks, not human review; the label ``AUTOMATED_MODEL``
keeps that visible on every score.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from services.agentic.contracts import LaneName, LaneResponse
from services.agentic.cues import (
    ACCESSIBLE,
    ALTERNATIVE,
    ARTIFACT,
    BARRIER,
    COMMITMENT,
    COMPLEX,
    CUES_VERSION,
    DISSATISFIED,
    FREQUENCY,
    GAP,
    GPU,
    INACCESSIBLE,
    INTEGRATION,
    LEGAL,
    PAIN,
    PLATFORM,
    PRIVACY,
    PRIVATE_ARTIFACT,
    PROTOTYPE,
    SAFETY,
    SEVERE,
    VALUE,
    WORKAROUND,
    excerpt_around,
    technologies_in,
)
from services.agentic.scorers import DRAFT_CHECKS, LANE_DIMENSIONS
from services.shared.schemas import DimensionScore, EvidenceItem, StudentProfile
from services.workflow_providers import niche_tokens, relevance_tokens

AUTOMATED_RUBRIC_VERSION = "rubric-v1-auto"
AUTOMATED_MODEL = f"automated-check-assessor-v1+{CUES_VERSION}"
METHOD = "m9-lane-check-assessor-v1"


@dataclass(frozen=True)
class Check:
    state: str  # supported | contradicted | unknown
    evidence_id: str | None = None
    rationale: str = ""


UNKNOWN = Check("unknown")


class Assessment:
    """Inputs shared by every lane for one idea."""

    def __init__(self, idea: str, profile: StudentProfile | None, evidence: list[EvidenceItem]):
        self.idea = idea
        self.profile = profile
        terms = niche_tokens(idea)
        relevant = [item for item in evidence if terms & relevance_tokens(item.quote)]
        self.items = relevant or list(evidence)
        self.terms = terms

    def find(self, pattern, *, skip: frozenset[str] = frozenset()) -> tuple[EvidenceItem, str] | None:
        for item in self.items:
            if item.evidence_id in skip:
                continue
            excerpt = excerpt_around(item.quote, pattern, 120)
            if excerpt:
                return item, excerpt
        return None

    def cue_check(self, pattern, label: str, state: str = "supported") -> Check:
        hit = self.find(pattern)
        if not hit:
            return UNKNOWN
        item, excerpt = hit
        return Check(state, item.evidence_id, f"{label}: \"{excerpt}\"")

    def anchor(self) -> str | None:
        return self.items[0].evidence_id if self.items else None

    def overlap(self, item: EvidenceItem) -> float:
        return len(self.terms & relevance_tokens(item.quote)) / len(self.terms) if self.terms else 0.0


def _score(dimension: str, checks: dict[str, Check], extra: dict[str, float | int | str | bool]) -> DimensionScore:
    assessed = {name: check for name, check in checks.items() if check.state != "unknown" and check.evidence_id}
    supported = sum(check.state == "supported" for check in assessed.values())
    features: dict[str, float | int | str | bool] = {
        "assessed_check_count": len(assessed), "supported_check_count": supported, **extra,
        **{f"check_{name}": checks[name].state for name in DRAFT_CHECKS[dimension]},
    }
    if len(assessed) < 3:
        return DimensionScore(dimension=dimension, score=0, confidence=0, evidence_ids=[], features=features,
                              reason=f"Abstained: only {len(assessed)} of 5 rubric checks could be assessed "
                                     "from retrieved evidence.",
                              rubric_version=AUTOMATED_RUBRIC_VERSION, model=AUTOMATED_MODEL)
    score = min(len(assessed), math.floor(5 * supported / len(assessed) + 0.5))
    cited = sorted({check.evidence_id for check in assessed.values() if check.evidence_id})
    confidence = round(min(0.85, 0.2 + 0.1 * len(assessed) + 0.05 * min(4, len(cited))), 2)
    reason = "Automated checks — " + " | ".join(
        f"{name}={check.state} [{check.evidence_id}] {check.rationale}" for name, check in assessed.items())
    return DimensionScore(dimension=dimension, score=score, confidence=confidence, evidence_ids=cited,
                          features=features, reason=reason[:4000],
                          rubric_version=AUTOMATED_RUBRIC_VERSION, model=AUTOMATED_MODEL)


def demand_pain(a: Assessment) -> list[DimensionScore]:
    pain_items = [item for item in a.items if PAIN.search(item.quote)]
    sources = {item.url for item in pain_items}
    two = (Check("supported", pain_items[1].evidence_id, f"{len(sources)} distinct sources report pain")
           if len(sources) >= 2 else UNKNOWN)
    checks = {
        "target_reports_problem": a.cue_check(PAIN, "pain reported"),
        "weekly_problem": a.cue_check(FREQUENCY, "recurrence cue"),
        "two_users_report": two,
        "workaround_spend": a.cue_check(WORKAROUND, "workaround or spend"),
        "user_commitment": a.cue_check(COMMITMENT, "commitment cue"),
    }
    return [_score("demand_pain", checks, {"pain_sources": len(sources)})]


def competition_differentiation(a: Assessment) -> list[DimensionScore]:
    alternatives = [item for item in a.items if ALTERNATIVE.search(item.quote) or a.overlap(item) >= 0.5]
    best = max(a.items, key=a.overlap, default=None)
    best_overlap = a.overlap(best) if best else 0.0
    duplicate = best is not None and len(a.terms) >= 3 and best_overlap >= 0.8
    if duplicate and best is not None:
        complete = Check("contradicted", best.evidence_id, f"listing covers {best_overlap:.0%} of the idea's terms")
    elif best is not None and best_overlap < 0.5:
        complete = Check("supported", best.evidence_id, f"closest listing covers {best_overlap:.0%} of terms")
    else:
        complete = UNKNOWN
    assessed = (Check("supported", a.items[1].evidence_id, f"{len(a.items)} related listings reviewed")
                if len(a.items) >= 2 else UNKNOWN)
    if len(alternatives) >= 3:
        few = Check("contradicted", alternatives[2].evidence_id, f"{len(alternatives)} alternatives found")
    elif a.items:
        few = Check("supported", a.items[0].evidence_id, f"{len(alternatives)} alternatives found")
    else:
        few = UNKNOWN
    competition = _score("competition", {
        "two_alternatives_assessed": assessed,
        "at_most_two_alternatives": few,
        "no_complete_alternative": complete,
        "no_exclusive_barrier": a.cue_check(BARRIER, "barrier cue", "contradicted"),
        "users_dissatisfied": a.cue_check(DISSATISFIED, "dissatisfaction"),
    }, {"alternative_count": len(alternatives), "duplicate_product": duplicate,
        "max_term_overlap": round(best_overlap, 3)})
    gap = a.find(GAP)
    unmet = Check("supported", gap[0].evidence_id, f"gap: \"{gap[1]}\"") if gap else UNKNOWN
    addresses = UNKNOWN
    if gap and len(relevance_tokens(a.idea) & relevance_tokens(gap[1])) >= 2:
        addresses = Check("supported", gap[0].evidence_id, "idea shares terms with the gap excerpt")
    if duplicate and best is not None:
        better = Check("contradicted", best.evidence_id, "a near-identical listing exists")
    elif complete.state == "supported" and unmet.state == "supported":
        better = Check("supported", unmet.evidence_id, "no complete alternative and an unmet need")
    else:
        better = UNKNOWN
    differentiation = _score("differentiation", {
        "unmet_need": unmet, "feature_addresses_need": addresses,
        "user_values_benefit": a.cue_check(VALUE, "stated value"),
        "better_than_alternative": better, "repeatable_demonstration": UNKNOWN,
    }, {})
    return [competition, differentiation]


def estimated_hours(idea: str, team_size: int) -> float:
    complexity = {match.group(0).lower() for match in COMPLEX.finditer(idea)}
    integrations = {match.group(0).lower() for match in INTEGRATION.finditer(idea)}
    total = 40 + 30 * len(complexity) + 15 * len(integrations) + (60 if GPU.search(idea) else 0)
    return round(total / max(1, team_size), 1)


def feasibility(a: Assessment) -> list[DimensionScore]:
    profile = a.profile
    anchor = a.anchor()
    if profile is None or anchor is None:
        return [_score(name, {check: UNKNOWN for check in DRAFT_CHECKS[name]}, {})
                for name in ("feasibility", "learning")]
    hours = estimated_hours(a.idea, profile.team_size)
    available = profile.hours_per_week * profile.weeks_available
    skills = {skill.lower() for skill in profile.skills}
    required = technologies_in(a.idea) or set().union(*(technologies_in(i.quote) for i in a.items[:3]))
    covered = required & skills
    if required:
        skill_check = (Check("supported", anchor, f"profile covers {sorted(covered)} of {sorted(required)}")
                       if len(covered) * 2 >= len(required) else
                       Check("contradicted", anchor, f"profile lacks {sorted(required - skills)}")
                       if not covered else UNKNOWN)
    else:
        skill_check = Check("supported", anchor, "no specialised stack detected; profile lists skills") \
            if skills else UNKNOWN
    needs_gpu = bool(GPU.search(a.idea))
    access = (a.cue_check(INACCESSIBLE, "access restriction", "contradicted")
              if a.find(INACCESSIBLE) else a.cue_check(ACCESSIBLE, "accessible dependency"))
    feas = _score("feasibility", {
        "fits_hours": Check("supported" if hours <= available else "contradicted", anchor,
                            f"estimate {hours:g}h per person vs {available:g}h available (profile-derived)"),
        "skills_available": skill_check,
        "compute_available": Check("supported" if not needs_gpu or profile.compute in ("free_gpu", "paid")
                                   else "contradicted", anchor,
                                   f"GPU needed={needs_gpu}, compute={profile.compute or 'unspecified'}"),
        "dependencies_accessible": access,
        "prototype_within_constraints": a.cue_check(PROTOTYPE, "comparable prototype built"),
    }, {"estimated_hours": hours, "available_hours": available, "needs_gpu": needs_gpu})
    desired = {word.lower() for interest in profile.interests for word in interest.split()} | \
        technologies_in(" ".join(profile.interests))
    used = technologies_in(a.idea) | relevance_tokens(a.idea)
    matched = sorted(desired & used)
    one = (Check("supported", anchor, f"uses desired skill {matched[0]}") if matched
           else Check("contradicted", anchor, "no stated interest is exercised") if desired else UNKNOWN)
    two = (Check("supported", anchor, f"uses {matched[:2]}") if len(matched) >= 2
           else Check("contradicted", anchor, "fewer than two stated interests exercised") if desired else UNKNOWN)
    shareable = (Check("contradicted", anchor, "idea describes a private artifact") if PRIVATE_ARTIFACT.search(a.idea)
                 else Check("supported", anchor, f"goal {profile.goal.value} favours a public artifact")
                 if profile.goal.value in ("portfolio", "startup") else UNKNOWN)
    learning = _score("learning", {
        "one_desired_skill": one, "two_desired_skills": two,
        "artifact_produced": Check("supported", anchor, "idea describes a software artifact")
        if ARTIFACT.search(a.idea) else UNKNOWN,
        "artifact_shareable": shareable, "evaluation_documented": UNKNOWN,
    }, {"matched_interests": len(matched)})
    return [feas, learning]


def risk(a: Assessment) -> list[DimensionScore]:
    anchor = a.anchor()

    def concern(pattern, label: str) -> Check:
        hit = a.find(pattern)
        if hit:
            return Check("contradicted", hit[0].evidence_id, f"{label} cue in source: \"{hit[1]}\"")
        if pattern.search(a.idea) and anchor:
            return Check("contradicted", anchor, f"{label} cue in the idea text")
        if anchor and len(a.items) >= 3:
            return Check("supported", anchor, f"no {label} cue in idea or {len(a.items)} related sources")
        return UNKNOWN

    checks = {
        "no_legal_concern": concern(LEGAL, "legal"),
        "no_privacy_concern": concern(PRIVACY, "privacy"),
        "no_safety_concern": concern(SAFETY, "safety"),
        "no_platform_concern": concern(PLATFORM, "platform"),
        "dependencies_reviewed": UNKNOWN,
    }
    return [_score("risk", checks, {"legal_safety_blocker": bool(SEVERE.search(a.idea))})]


LANES = {
    "demand_pain": demand_pain,
    "competition_differentiation": competition_differentiation,
    "feasibility": feasibility,
    "risk": risk,
}


def score_lane(lane: LaneName, idea: str, profile: StudentProfile | None,
               evidence: list[EvidenceItem]) -> LaneResponse:
    scores = LANES[lane](Assessment(idea, profile, evidence))
    if [score.dimension for score in scores] != list(LANE_DIMENSIONS[lane]):
        raise ValueError(f"{lane} must return {LANE_DIMENSIONS[lane]}")
    known = {item.evidence_id for item in evidence}
    if any(set(score.evidence_ids) - known for score in scores):
        raise ValueError("lane cited evidence that was not supplied")
    return LaneResponse(lane=lane, scores=scores, method=METHOD,
                        abstained=[score.dimension for score in scores if score.confidence == 0])
