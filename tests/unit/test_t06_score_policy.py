import pytest

from fine_tuning.score_policy import validate_proposed_score
from services.shared.schemas import DimensionScore


def score(statuses, value, confidence):
    return DimensionScore(
        dimension="risk",
        score=value,
        confidence=confidence,
        evidence_ids=["e1"] if confidence else [],
        reason="fixture",
        rubric_version="rubric-v1",
        features={f"check_{i}": status for i, status in enumerate(statuses, 1)},
    )


@pytest.mark.parametrize(
    ("statuses", "value", "confidence"),
    [
        (["supported", "supported", "unknown", "unknown", "unknown"], 0, 0),
        (["supported"] * 3 + ["unknown"] * 2, 3, 0.4),
        (["supported"] * 4 + ["unknown"], 4, 0.4),
        (["supported"] * 5, 5, 0.6),
        (["supported"] * 2 + ["contradicted"] + ["unknown"] * 2, 3, 0.2),
    ],
)
def test_coverage_caps_and_unknowns(statuses, value, confidence):
    validate_proposed_score(score(statuses, value, confidence))


@pytest.mark.parametrize(
    ("statuses", "value", "confidence"),
    [
        (["supported"] * 2 + ["unknown"] * 3, 5, 0.4),
        (["supported"] * 3 + ["unknown"] * 2, 5, 0.4),
        (["supported"] * 4 + ["unknown"], 5, 0.4),
        (["supported"] * 3 + ["unknown"] * 2, 3, 0.6),
        (["supported"] * 3 + ["unknown"] + ["invalid"], 3, 0.4),
    ],
)
def test_rejects_unsupported_scores(statuses, value, confidence):
    with pytest.raises(ValueError):
        validate_proposed_score(score(statuses, value, confidence))
