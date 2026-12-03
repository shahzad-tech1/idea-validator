import hashlib
import json

import pytest

from fine_tuning.compare import validate_reports
from fine_tuning.dataset import canonical
from fine_tuning.evaluate import evaluate, verify_training_run
from fine_tuning.predict import validate_examples
from services.shared.schemas import DIMENSION_NAMES


def test_official_gate_requires_content_bound_review_and_disjoint_splits(tmp_path):
    scores = [{"dimension": name, "score": 0, "confidence": 0, "evidence_ids": [],
               "reason": "No evidence", "rubric_version": "rubric-v1"} for name in DIMENSION_NAMES]
    messages = [{"role": "system", "content": "system"},
                {"role": "user", "content": json.dumps({"idea": "test idea", "rubric": "rubric-v1", "evidence": []})},
                {"role": "assistant", "content": json.dumps({"scores": scores})}]
    digest = hashlib.sha256(canonical(messages).encode()).hexdigest()
    row = {"id": "test", "messages": messages, "content_sha256": digest, "hand_checked": True,
           "origin": "m9_rule_teacher", "rubric_version": "rubric-v1"}
    predictions = [{"id": "test", "response": "{}"}]
    def split_row(key):
        msg = [{"content": "system"}, {"content": json.dumps({"claim": key})}, {"content": "{}"}]
        return {"id": key, "messages": msg, "content_sha256": hashlib.sha256(canonical(msg).encode()).hexdigest()}
    train = [split_row("train example")]
    validation = [split_row("validation example")]
    with pytest.raises(ValueError, match="requires test reviews"):
        evaluate([row], predictions)
    reviews = tmp_path / "reviews.jsonl"
    review = {"example_id": "test", "content_sha256": digest, "reviewer_kind": "human",
              "reviewer": "test reviewer", "note": "test record", "decision": "accepted",
              "reviewed_on": "2026-01-01", "attestation_ref": "test attestation"}
    reviews.write_text(json.dumps(review) + "\n", encoding="utf-8")
    assert evaluate([row], predictions, reviews=reviews, train=train, validation=validation)["evaluation_mode"] == "human_reviewed_test"
    with pytest.raises(ValueError, match="disjoint"):
        evaluate([row], predictions, reviews=reviews, train=[row], validation=validation)
    review["content_sha256"] = "stale"
    reviews.write_text(json.dumps(review) + "\n", encoding="utf-8")
    with pytest.raises(ValueError, match="stale"):
        evaluate([row], predictions, reviews=reviews, train=train, validation=validation)


def test_compare_rejects_mixed_configuration():
    report = dict(examples_sha256="a" * 64, metric="m", total=1, rubric_version="v1",
                  evaluation_mode="unofficial_draft", evaluation_config="v1", reviews_sha256=None,
                  train_sha256=None, validation_sha256=None, predictions_sha256="b" * 64)
    reports = {name: dict(report) for name in ("base", "finetuned", "hosted")}
    validate_reports(reports)
    reports["hosted"]["rubric_version"] = "v2"
    with pytest.raises(ValueError, match="same"):
        validate_reports(reports)


def test_prediction_rejects_duplicate_ids():
    with pytest.raises(ValueError, match="unique"):
        validate_examples([{"id": "a"}, {"id": "a"}])


def test_scorer_metrics_and_measurement_coverage():
    def score(name, value, citations):
        return {"dimension": name, "score": value, "confidence": 0.5,
                "evidence_ids": citations, "reason": "example", "rubric_version": "v1"}
    target = {"scores": [score(name, 2, ["e1"]) for name in DIMENSION_NAMES]}
    answer = {"scores": [score(name, 3 if index < 3 else 4, [] if index == 0 else ["e1"])
                         for index, name in enumerate(DIMENSION_NAMES)]}
    row = {"id": "a", "messages": [{"content": json.dumps({"evidence": [{"evidence_id": "e1"}]})},
                                    {"content": json.dumps(target)}]}
    result = evaluate([row], [{"id": "a", "response": json.dumps(answer), "latency_ms": 25}], unofficial=True)
    assert result["score_mean_absolute_error"] == 1.5
    assert result["score_within_one_rate"] == 0.5
    assert result["valid_json_rate"] == 1
    assert result["valid_citation_rate"] == 0
    assert result["missing_citations_by_dimension"]["demand_pain"] == 1
    assert result["mean_latency_ms"] == 25
    assert result["total_cost_usd"] is None


def test_abstentions_are_not_scored_as_quality_judgments():
    scores = [{"dimension": name, "score": 0, "confidence": 0, "evidence_ids": [],
               "reason": "Insufficient evidence", "rubric_version": "v1"} for name in DIMENSION_NAMES]
    answer = {"scores": scores}
    row = {"id": "a", "messages": [{"content": '{"evidence": []}'}, {"content": json.dumps(answer)}]}
    report = evaluate([row], [{"id": "a", "response": json.dumps(answer)}], unofficial=True)
    assert report["score_mean_absolute_error"] is None
    assert report["abstention_agreement"] == 1


def test_comparison_rejects_unknown_official_review_hash():
    report = dict(examples_sha256="a" * 64, metric="m", total=1, rubric_version="v1",
                  evaluation_mode="human_reviewed_test", evaluation_config="v1", reviews_sha256=None,
                  train_sha256="c" * 64, validation_sha256="d" * 64, predictions_sha256="b" * 64)
    with pytest.raises(ValueError, match="review hash"):
        validate_reports({name: dict(report) for name in ("base", "finetuned", "hosted")})


def test_tuned_evaluation_must_match_recorded_training_splits():
    expected = {"train": "a", "validation": "b", "test": "c"}
    verify_training_run({"split_sha256": expected}, expected)
    with pytest.raises(ValueError, match="split hashes"):
        verify_training_run({"split_sha256": {**expected, "test": "other"}}, expected)
