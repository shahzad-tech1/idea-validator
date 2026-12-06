import json

import pytest

from fine_tuning.compare import validate_reports
from fine_tuning.evaluate import evaluate
from services.shared.schemas import DIMENSION_NAMES


def response(citations=None, assessed=1):
    return {
        "scores": [
            {
                "dimension": name,
                "score": 2 if i < assessed else 0,
                "confidence": 0.5 if i < assessed else 0,
                "evidence_ids": (citations or []) if i == 0 else [],
                "reason": "fixture",
                "rubric_version": "v1",
            }
            for i, name in enumerate(DIMENSION_NAMES)
        ]
    }


def example(key):
    return {
        "id": key,
        "messages": [
            {"content": json.dumps({"evidence": [{"evidence_id": "real"}]})},
            {"content": json.dumps(response(["real"]))},
        ],
    }


def test_id_percentage_and_cost_include_failed_predictions():
    predictions = [
        {
            "id": "a",
            "response": json.dumps(response(["real", "invented", "real"], 2)),
            "cost_usd": 0.03,
        },
        {"id": "b", "response": "not json", "cost_usd": 0.02},
        {"id": "c", "response": json.dumps({"scores": []}), "cost_usd": 0.01},
    ]
    report = evaluate(
        [example(p["id"]) for p in predictions], predictions, unofficial=True
    )
    assert report["real_evidence_id_count"] == 2
    assert report["cited_evidence_id_count"] == 3
    assert report["real_evidence_id_percentage"] == pytest.approx(200 / 3)
    assert report["valid_citation_rate"] == 0
    assert report["scored_dimensions"] == 2
    assert report["cost_per_score_usd"] == pytest.approx(0.03)


def test_missing_cost_and_empty_denominators_are_not_zero():
    prediction = {"id": "a", "response": json.dumps(response([], 0)), "cost_usd": 0}
    report = evaluate([example("a")], [prediction], unofficial=True)
    assert report["real_evidence_id_percentage"] is None
    assert report["cost_per_score_usd"] is None
    assert report["scored_dimensions"] == 0
    prediction["response"] = json.dumps(response(["real"]))
    del prediction["cost_usd"]
    report = evaluate([example("a")], [prediction], unofficial=True)
    assert report["real_evidence_id_percentage"] == 100
    assert report["cost_per_score_usd"] is None
    prediction["cost_usd"] = 0
    assert (
        evaluate([example("a")], [prediction], unofficial=True)["cost_per_score_usd"]
        == 0
    )


def test_partial_cost_coverage_and_invalid_reference():
    invalid_reference = example("a")
    invalid_reference["messages"][-1]["content"] = "{}"
    predictions = [
        {"id": "a", "response": json.dumps(response(["real"])), "cost_usd": 0.2},
        {"id": "b", "response": json.dumps(response(["invented"]))},
    ]
    report = evaluate([invalid_reference, example("b")], predictions, unofficial=True)
    assert report["invalid_scorer_references"] == 1
    assert report["schema_valid"] == 2
    assert report["citation_membership_valid"] == 1
    assert report["real_evidence_id_percentage"] == 50
    assert report["scored_dimensions"] == 2
    assert report["measurement_counts"]["cost_usd"] == 1
    assert report["cost_per_score_usd"] is None


def test_evidence_id_metric_excludes_schema_invalid_prediction():
    malformed = response(["real", "invented"])
    malformed["scores"][-1]["dimension"] = malformed["scores"][0]["dimension"]
    report = evaluate(
        [example("a")],
        [{"id": "a", "response": json.dumps(malformed)}],
        unofficial=True,
    )

    assert report["schema_valid"] == 0
    assert report["real_evidence_id_count"] == 0
    assert report["cited_evidence_id_count"] == 0
    assert report["real_evidence_id_percentage"] is None
    assert report["scored_dimensions"] == 0


def test_nonstandard_json_constants_are_invalid():
    prediction = {
        "id": "a",
        "response": json.dumps(response(["real"]))[:-1] + ', "extra": NaN}',
    }
    report = evaluate([example("a")], [prediction], unofficial=True)
    assert report["invalid_json"] == 1
    assert report["valid_json_rate"] == 0


def test_missing_citations_counted_with_invalid_reference():
    row = example("a")
    row["messages"][-1]["content"] = "{}"
    report = evaluate(
        [row], [{"id": "a", "response": json.dumps(response())}], unofficial=True
    )
    assert report["schema_valid"] == 1
    assert report["missing_citations_positive_confidence"] == 1


def test_comparison_rejects_old_metric_definition():
    prediction = {
        "id": "a",
        "response": json.dumps(response(["real"])),
        "cost_usd": 0.1,
    }
    report = evaluate([example("a")], [prediction], unofficial=True)
    report.update(
        examples_sha256="a" * 64,
        predictions_sha256="b" * 64,
        rubric_version="v1",
        reviews_sha256=None,
        train_sha256=None,
        validation_sha256=None,
    )
    reports = {name: dict(report) for name in ("base", "finetuned", "hosted")}
    validate_reports(reports)
    reports["hosted"]["evaluation_config"] = (
        "score-response-v4-assessed-reference-coverage"
    )
    with pytest.raises(ValueError, match="same"):
        validate_reports(reports)
