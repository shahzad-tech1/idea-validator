from services.m11_verdict.challenge import apply_challenge
from services.shared.schemas import DimensionScore


def scores() -> list[DimensionScore]:
    return [
        DimensionScore(
            dimension="risk",
            score=4,
            confidence=0.9,
            evidence_ids=["e1", "e2"],
            reason="test",
            rubric_version="v1",
        )
    ]


def test_only_accepted_evidence_backed_objections_change_scores() -> None:
    adjusted = apply_challenge(
        scores(),
        [
            {"dimension": "risk", "accepted": True, "evidence_ids": ["e1"]},
            {"dimension": "risk", "accepted": False, "evidence_ids": ["e2"]},
        ],
    )
    assert adjusted[0].score == 3.5
    assert adjusted[0].confidence == 0.8


def test_challenge_penalty_is_capped() -> None:
    adjusted = apply_challenge(
        scores(), [{"dimension": "risk", "accepted": True, "evidence_ids": ["e1"]}] * 5
    )
    assert adjusted[0].score == 3
    assert adjusted[0].confidence == 0.4
