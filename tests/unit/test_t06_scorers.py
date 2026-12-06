import pytest

from services.agentic.scorers import LANE_DIMENSIONS, score_lanes
from services.shared.schemas import DimensionScore


def scorer(lane: str, evidence_ids: list[str], rubric: str) -> list[DimensionScore]:
    return [
        DimensionScore(
            dimension=dimension,
            score=3,
            confidence=0.8,
            evidence_ids=evidence_ids,
            reason=lane,
            rubric_version=rubric,
        )
        for dimension in LANE_DIMENSIONS[lane]
    ]


def test_four_lanes_cover_each_dimension_once() -> None:
    results = score_lanes("idea", ["e1"], "rubric-v1", scorer)
    dimensions = [score.dimension for result in results for score in result.scores]
    assert len(dimensions) == 6
    assert len(set(dimensions)) == 6
    assert all(result.abstained is False for result in results)


def test_missing_evidence_abstains_all_lanes() -> None:
    results = score_lanes("idea", [], "rubric-v1", scorer)
    assert len(results) == 4
    assert all(result.abstained for result in results)
    assert all(not result.scores for result in results)


def test_invalid_lane_output_fails_closed() -> None:
    def invalid(
        lane: str, evidence_ids: list[str], rubric: str
    ) -> list[DimensionScore]:
        return []

    with pytest.raises(ValueError, match="returned dimensions"):
        score_lanes("idea", ["e1"], "rubric-v1", invalid)


def test_unknown_citation_fails_closed() -> None:
    def invalid(
        lane: str, evidence_ids: list[str], rubric: str
    ) -> list[DimensionScore]:
        return scorer(lane, ["not-retrieved"], rubric)

    with pytest.raises(ValueError, match="invalid evidence"):
        score_lanes("idea", ["e1"], "rubric-v1", invalid)
