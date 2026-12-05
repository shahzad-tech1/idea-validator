from dataclasses import replace
from datetime import UTC, datetime

import pytest

from services.agentic.scorers import (
    DRAFT_CHECKS,
    DRAFT_MODEL,
    DRAFT_RUBRIC_VERSION,
    DraftObservation,
    score_draft,
)
from services.shared.schemas import DIMENSION_NAMES, EvidenceItem


def evidence(identifier: str = "a") -> EvidenceItem:
    return EvidenceItem(
        evidence_id=identifier,
        card_id=identifier,
        quote="Reviewed facts for the check",
        source="source",
        url="https://source.example/item",
        retrieved_at=datetime(2026, 1, 1, tzinfo=UTC),
    )


def observations(dimension: str, count: int) -> list[DraftObservation]:
    return [
        DraftObservation(
            dimension,
            check,
            index < count,
            "a",
            "Reviewed facts",
            "Human assessment of this check",
        )
        for index, check in enumerate(DRAFT_CHECKS[dimension])
    ]


def test_opt_in_and_rubric_version_are_required() -> None:
    with pytest.raises(ValueError, match="opt-in"):
        score_draft([evidence()], observations("risk", 5))
    with pytest.raises(ValueError, match="version"):
        score_draft([], [], opt_in=True, rubric_version="rubric-v1")


@pytest.mark.parametrize("dimension", DIMENSION_NAMES)
@pytest.mark.parametrize("count", range(6))
def test_each_dimension_calculates_every_level(dimension: str, count: int) -> None:
    results = score_draft([evidence()], observations(dimension, count), opt_in=True)
    scores = [score for lane in results for score in lane.scores]
    assert len(scores) == 1
    score = scores[0]
    assert score.dimension == dimension and score.score == count
    assert score.evidence_ids == ["a"] and score.confidence == 0.6
    assert score.features["supported_check_count"] == count
    assert score.features["assessed_check_count"] == 5
    assert score.rubric_version == DRAFT_RUBRIC_VERSION and score.model == DRAFT_MODEL
    assert f"{DRAFT_CHECKS[dimension][0]}=" in score.reason


def test_partial_checks_abstain_and_zero_is_an_assessed_score() -> None:
    results = score_draft(
        [evidence()],
        observations("competition", 0)[:3] + observations("risk", 2)[:2],
        opt_in=True,
    )
    assert results[1].abstained and "differentiation" in results[1].reason
    assert results[1].scores[0].score == 0 and results[1].scores[0].evidence_ids == [
        "a"
    ]
    assert (
        results[3].abstained
        and not results[3].scores
        and "dependencies_reviewed" in results[3].reason
    )


@pytest.mark.parametrize("dimension", DIMENSION_NAMES)
@pytest.mark.parametrize("assessed", [3, 4, 5])
def test_partial_assessments_use_assessed_denominator_and_cap(
    dimension: str, assessed: int
) -> None:
    expected_scores = {3: [0, 2, 3, 3], 4: [0, 1, 3, 4, 4], 5: [0, 1, 2, 3, 4, 5]}
    for supported in range(assessed + 1):
        judgments = observations(dimension, supported)[:assessed]
        results = score_draft([evidence()], judgments, opt_in=True)
        score = next(score for lane in results for score in lane.scores)
        assert score.score == expected_scores[assessed][supported]
        assert score.confidence == (0.6 if assessed == 5 else 0.4)
        assert score.features["supported_check_count"] == supported
        assert score.features["assessed_check_count"] == assessed
        assert score.score <= assessed


@pytest.mark.parametrize("assessed", [0, 1, 2])
def test_fewer_than_three_assessments_abstain(assessed: int) -> None:
    results = score_draft(
        [evidence()], observations("risk", assessed)[:assessed], opt_in=True
    )
    assert results[3].abstained and not results[3].scores


def test_partial_lane_retains_score_when_other_dimension_abstains() -> None:
    judgments = (
        observations("competition", 3)[:3] + observations("differentiation", 2)[:2]
    )
    lane = score_draft([evidence()], judgments, opt_in=True)[1]
    assert lane.abstained and "differentiation" in lane.reason
    assert len(lane.scores) == 1 and lane.scores[0].score == 3


def test_complete_input_produces_six_scores_in_lane_order() -> None:
    judgments = [
        item for dimension in DIMENSION_NAMES for item in observations(dimension, 5)
    ]
    results = score_draft([evidence()], list(reversed(judgments)), opt_in=True)
    assert all(not lane.abstained for lane in results)
    assert {score.dimension for lane in results for score in lane.scores} == set(
        DIMENSION_NAMES
    )
    assert all(score.score == 5 for lane in results for score in lane.scores)


def test_implication_contradiction_fails_closed() -> None:
    items = observations("learning", 0)
    items[1] = replace(items[1], supported=True)
    with pytest.raises(ValueError, match="inconsistent"):
        score_draft([evidence()], items, opt_in=True)


@pytest.mark.parametrize(
    "items, judgments, message",
    [
        (
            [evidence()],
            [replace(observations("risk", 1)[0], evidence_id="missing")],
            "unknown evidence",
        ),
        ([evidence(), evidence()], [], "unique"),
        (
            [evidence()],
            observations("risk", 1) + observations("risk", 1),
            "duplicate observation",
        ),
        ([evidence()], [replace(observations("risk", 1)[0], supported=1)], "boolean"),
        (
            [evidence()],
            [replace(observations("risk", 1)[0], check="invented")],
            "unknown check",
        ),
        (
            [evidence()],
            [replace(observations("risk", 1)[0], excerpt="invented")],
            "excerpt",
        ),
        (
            [evidence()],
            [replace(observations("risk", 1)[0], rationale="  ")],
            "rationale",
        ),
    ],
)
def test_invalid_observations_fail_closed(items, judgments, message) -> None:
    with pytest.raises(ValueError, match=message):
        score_draft(items, judgments, opt_in=True)
