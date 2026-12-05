from uuid import uuid4

from services.m11_verdict.challenge import apply_challenge
from services.m11_verdict.engine import compute_verdict
from services.shared.schemas import (
    DimensionScore,
    GoalPreset,
    StudentProfile,
    VerdictInput,
    VerdictLabel,
)


def _profile(hours: float) -> StudentProfile:
    return StudentProfile(
        user_id=uuid4(),
        skills=["Python"],
        hours_per_week=hours,
        weeks_available=12,
        team_size=2 if hours > 20 else 1,
        compute="CPU",
        goal=GoalPreset.PORTFOLIO,
        profile_version=1,
    )


def _scores(*, evidence: int = 5, estimated_hours: int = 1000) -> list[DimensionScore]:
    ids = [f"source-{index}" for index in range(evidence)]
    result = []
    for dimension, score in (
        ("demand_pain", 4.5),
        ("competition", 3.5),
        ("differentiation", 4.0),
        ("feasibility", 4.5),
        ("risk", 4.0),
        ("learning", 4.5),
    ):
        features = (
            {"estimated_hours": estimated_hours} if dimension == "feasibility" else {}
        )
        result.append(
            DimensionScore(
                dimension=dimension,
                score=score,
                confidence=0.9,
                evidence_ids=ids,
                features=features,
                reason="recorded deterministic fixture",
                rubric_version="v1",
            )
        )
    return result


def _input(profile: StudentProfile, scores: list[DimensionScore]) -> VerdictInput:
    return VerdictInput(
        idea_id="journey-idea",
        profile=profile,
        scores=scores,
        rubric_version="v1",
        profile_version=1,
    )


def test_same_idea_has_different_team_and_solo_feasibility_verdicts() -> None:
    scores = _scores(estimated_hours=500)
    team = compute_verdict(_input(_profile(200), scores))
    solo = compute_verdict(_input(_profile(20), scores))
    assert team.verdict == VerdictLabel.GO
    assert solo.verdict == VerdictLabel.NO_GO
    assert solo.gates["feasibility"] == "fail"


def test_insufficient_evidence_and_challenge_are_end_to_end() -> None:
    insufficient = compute_verdict(_input(_profile(20), _scores(evidence=1)))
    assert insufficient.verdict == VerdictLabel.INSUFFICIENT_EVIDENCE

    scores = _scores()
    adjusted = apply_challenge(
        scores,
        [{"accepted": True, "dimension": "demand_pain", "evidence_ids": ["source-1"]}],
    )
    assert adjusted[0].score == 4.0
    assert adjusted[0].confidence == 0.8


def test_what_if_journey_returns_actionable_v2_suggestion() -> None:
    scores = _scores()
    for score in scores:
        score.score = 3.2
    result = compute_verdict(_input(_profile(200), scores), what_if=True)
    assert result.verdict in {VerdictLabel.GO, VerdictLabel.PIVOT, VerdictLabel.NO_GO}
    assert result.what_if_suggestions
    assert any(
        suggestion.new_verdict == VerdictLabel.GO
        for suggestion in result.what_if_suggestions
    )
