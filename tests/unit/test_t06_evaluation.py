import hashlib
import json
import sys

import pytest

from fine_tuning.compare import validate_reports
from fine_tuning.dataset import canonical
from fine_tuning.evaluate import evaluate, verify_training_run
from fine_tuning.predict import validate_examples
from fine_tuning.train import training_review_binding, validate_rubric_approval
from services.shared.schemas import DIMENSION_NAMES


def test_official_gate_requires_content_bound_review_and_disjoint_splits(tmp_path):
    scores = [
        {
            "dimension": name,
            "score": 0,
            "confidence": 0,
            "evidence_ids": [],
            "features": {f"check_{i}": "unknown" for i in range(1, 6)},
            "reason": "No evidence",
            "rubric_version": "rubric-v1",
        }
        for name in DIMENSION_NAMES
    ]
    messages = [
        {"role": "system", "content": "system"},
        {
            "role": "user",
            "content": json.dumps(
                {"idea": "test idea", "rubric": "rubric-v1", "evidence": []}
            ),
        },
        {"role": "assistant", "content": json.dumps({"scores": scores})},
    ]
    digest = hashlib.sha256(canonical(messages).encode()).hexdigest()
    row = {
        "id": "test",
        "messages": messages,
        "content_sha256": digest,
        "hand_checked": True,
        "origin": "m9_rule_teacher",
        "rubric_version": "rubric-v1",
    }
    predictions = [{"id": "test", "response": "{}"}]

    def split_row(key):
        msg = [
            {"content": "system"},
            {"content": json.dumps({"claim": key})},
            {"content": "{}"},
        ]
        return {
            "id": key,
            "messages": msg,
            "content_sha256": hashlib.sha256(canonical(msg).encode()).hexdigest(),
        }

    train = [split_row("train example")]
    validation = [split_row("validation example")]
    with pytest.raises(ValueError, match="requires test reviews"):
        evaluate([row], predictions)
    reviews = tmp_path / "reviews.jsonl"
    review = {
        "example_id": "test",
        "content_sha256": digest,
        "reviewer_kind": "human",
        "reviewer": "test reviewer",
        "note": "test record",
        "decision": "accepted",
        "reviewed_on": "2026-01-01",
        "attestation_ref": "test attestation",
    }
    reviews.write_text(json.dumps(review) + "\n", encoding="utf-8")
    assert (
        evaluate(
            [row], predictions, reviews=reviews, train=train, validation=validation
        )["evaluation_mode"]
        == "human_reviewed_test"
    )
    hosted_row = {**row, "origin": "hosted_draft"}
    assert (
        evaluate(
            [hosted_row],
            predictions,
            reviews=reviews,
            train=train,
            validation=validation,
        )["evaluation_mode"]
        == "human_reviewed_test"
    )
    with pytest.raises(ValueError, match="disjoint"):
        evaluate(
            [row], predictions, reviews=reviews, train=[row], validation=validation
        )
    review["content_sha256"] = "stale"
    reviews.write_text(json.dumps(review) + "\n", encoding="utf-8")
    with pytest.raises(ValueError, match="stale"):
        evaluate(
            [row], predictions, reviews=reviews, train=train, validation=validation
        )


def test_compare_rejects_mixed_configuration():
    report = dict(
        examples_sha256="a" * 64,
        metric="m",
        total=1,
        rubric_version="v1",
        evaluation_mode="unofficial_draft",
        evaluation_config="v1",
        reviews_sha256=None,
        train_sha256=None,
        validation_sha256=None,
        predictions_sha256="b" * 64,
    )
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
        return {
            "dimension": name,
            "score": value,
            "confidence": 0.5,
            "evidence_ids": citations,
            "reason": "example",
            "rubric_version": "v1",
        }

    target = {"scores": [score(name, 2, ["e1"]) for name in DIMENSION_NAMES]}
    answer = {
        "scores": [
            score(name, 3 if index < 3 else 4, [] if index == 0 else ["e1"])
            for index, name in enumerate(DIMENSION_NAMES)
        ]
    }
    row = {
        "id": "a",
        "messages": [
            {"content": json.dumps({"evidence": [{"evidence_id": "e1"}]})},
            {"content": json.dumps(target)},
        ],
    }
    result = evaluate(
        [row],
        [{"id": "a", "response": json.dumps(answer), "latency_ms": 25}],
        unofficial=True,
    )
    assert result["score_mean_absolute_error"] == 1.5
    assert result["score_within_one_rate"] == 0.5
    assert result["valid_json_rate"] == 1
    assert result["valid_citation_rate"] == 0
    assert result["missing_citations_by_dimension"]["demand_pain"] == 1
    assert result["mean_latency_ms"] == 25
    assert result["total_cost_usd"] is None


def test_abstentions_are_not_scored_as_quality_judgments():
    scores = [
        {
            "dimension": name,
            "score": 0,
            "confidence": 0,
            "evidence_ids": [],
            "reason": "Insufficient evidence",
            "rubric_version": "v1",
        }
        for name in DIMENSION_NAMES
    ]
    answer = {"scores": scores}
    row = {
        "id": "a",
        "messages": [{"content": '{"evidence": []}'}, {"content": json.dumps(answer)}],
    }
    report = evaluate(
        [row], [{"id": "a", "response": json.dumps(answer)}], unofficial=True
    )
    assert report["score_mean_absolute_error"] is None
    assert report["abstention_agreement"] == 1


def test_comparison_rejects_unknown_official_review_hash():
    report = dict(
        examples_sha256="a" * 64,
        metric="m",
        total=1,
        rubric_version="v1",
        evaluation_mode="human_reviewed_test",
        evaluation_config="v1",
        reviews_sha256=None,
        train_sha256="c" * 64,
        validation_sha256="d" * 64,
        predictions_sha256="b" * 64,
    )
    with pytest.raises(ValueError, match="review hash"):
        validate_reports(
            {name: dict(report) for name in ("base", "finetuned", "hosted")}
        )


def test_tuned_evaluation_must_match_recorded_training_splits():
    expected = {"train": "a", "validation": "b", "test": "c"}
    binding = {
        "accepted_count": 1,
        "accepted_rows_sha256": "a",
        "training_reviews_sha256": "b",
    }
    verify_training_run(
        {"split_sha256": expected, "training_review_binding": binding},
        expected,
        binding,
    )
    with pytest.raises(ValueError, match="split hashes"):
        verify_training_run(
            {"split_sha256": {**expected, "test": "other"}}, expected, binding
        )
    with pytest.raises(ValueError, match="training reviews"):
        verify_training_run({"split_sha256": expected}, expected, binding)


def test_training_review_binding_allows_new_test_reviews_but_rejects_training_changes():
    messages = [{"role": "user", "content": "training content"}]
    digest = hashlib.sha256(canonical(messages).encode()).hexdigest()
    train = [{"id": "train", "messages": messages, "content_sha256": digest}]
    review = {
        "example_id": "train",
        "content_sha256": digest,
        "reviewer_kind": "human",
        "reviewer": "reviewer",
        "note": "checked",
        "decision": "accepted",
        "reviewed_on": "2026-01-01",
        "attestation_ref": "record",
    }

    def data(*records):
        return "".join(json.dumps(r) + "\n" for r in records).encode()

    binding = training_review_binding(train, data(review))
    test_review = {"example_id": "test", "decision": "accepted"}
    assert training_review_binding(train, data(test_review, review)) == binding
    assert (
        training_review_binding(train, data({**review, "decision": "rejected"}))
        != binding
    )
    assert (
        training_review_binding(train, data({**review, "note": "changed"})) != binding
    )
    assert training_review_binding(train, b"") != binding
    with pytest.raises(ValueError, match="stale"):
        training_review_binding(
            [{**train[0], "messages": [{"content": "changed"}]}], data(review)
        )
    with pytest.raises(ValueError, match="duplicate"):
        training_review_binding(train, data(review, review))


def test_rubric_approval_requires_exact_content_and_human_attestation(tmp_path):
    rubric = tmp_path / "rubric.md"
    checks = "; ".join(f"{i} `check_{i}`: criterion {i}" for i in range(1, 6))
    policy = "rubric_version: rubric-v1\n" + "\n".join(
        f"## {name}\n{checks}" for name in DIMENSION_NAMES
    )
    rubric.write_text(policy, encoding="utf-8")
    approval = tmp_path / "approval.json"
    with pytest.raises(FileNotFoundError):
        validate_rubric_approval(rubric, approval)
    record = {
        "rubric_sha256": hashlib.sha256(rubric.read_bytes()).hexdigest(),
        "rubric_version": "rubric-v1",
        "reviewer_kind": "human",
        "reviewer": "reviewer",
        "decision": "approved",
        "reviewed_on": "2026-01-01",
        "attestation_ref": "record",
    }
    approval.write_text(json.dumps(record), encoding="utf-8")
    binding = validate_rubric_approval(rubric, approval)
    assert binding["rubric_sha256"] == record["rubric_sha256"]
    approval.write_text(json.dumps({**record, "reviewer_kind": "ai"}), encoding="utf-8")
    with pytest.raises(ValueError, match="human approval"):
        validate_rubric_approval(rubric, approval)
    approval.write_text(
        json.dumps({**record, "rubric_version": "rubric-v2"}), encoding="utf-8"
    )
    with pytest.raises(ValueError, match="human approval"):
        validate_rubric_approval(rubric, approval)
    approval.write_text(json.dumps(record), encoding="utf-8")
    rubric.write_text(policy + "\nChanged", encoding="utf-8")
    with pytest.raises(ValueError, match="content-bound"):
        validate_rubric_approval(rubric, approval)
    rubric.write_text("rubric_version: rubric-v1\nUnrelated text", encoding="utf-8")
    approval.write_text(
        json.dumps(
            {**record, "rubric_sha256": hashlib.sha256(rubric.read_bytes()).hexdigest()}
        ),
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="six dimension"):
        validate_rubric_approval(rubric, approval)
    rubric.write_text(
        policy.replace("5 `check_5`", "5 missing_check", 1), encoding="utf-8"
    )
    with pytest.raises(ValueError, match="five named scoring checks"):
        validate_rubric_approval(rubric, approval)


def test_assessed_reference_coverage_counts_abstentions_and_invalid_predictions():
    def score(name, confidence):
        return {
            "dimension": name,
            "score": 3 if confidence else 0,
            "confidence": confidence,
            "evidence_ids": ["e1"] if confidence else [],
            "reason": "fixture",
            "rubric_version": "v1",
        }

    target = {"scores": [score(name, 0.5) for name in DIMENSION_NAMES]}
    partial = {
        "scores": [
            score(name, 0.5 if i == 0 else 0) for i, name in enumerate(DIMENSION_NAMES)
        ]
    }

    def row(key):
        return {
            "id": key,
            "messages": [
                {"content": '{"evidence": [{"evidence_id": "e1"}]}'},
                {"content": json.dumps(target)},
            ],
        }

    predictions = [
        {"id": "partial", "response": json.dumps(partial)},
        {"id": "bad-json", "response": "not JSON"},
        {"id": "bad-schema", "response": "{}"},
    ]
    result = evaluate([row(p["id"]) for p in predictions], predictions, unofficial=True)
    assert result["dimension_score_exact_agreement"] == 1
    assert result["assessed_reference_dimensions"] == 18
    assert result["assessed_reference_coverage"] == pytest.approx(1 / 18)
    assert result["missed_assessments"] == 17
    assert result["missed_assessments_invalid_prediction"] == 12
    assert result["missed_assessments_abstained"] == 5
    assert sum(result["missed_assessments_by_dimension"].values()) == 17


def test_evaluation_cli_verifies_training_reviews_after_test_review_added(
    tmp_path, monkeypatch
):
    from fine_tuning import evaluate as module
    from fine_tuning.dataset import jsonl, training_row

    def generic(key):
        return training_row(
            key,
            "curated",
            [
                {"role": "system", "content": "fixture"},
                {"role": "user", "content": json.dumps({"claim": key})},
                {"role": "assistant", "content": "{}"},
            ],
        )

    train, validation = generic("classroom scheduling"), generic("ocean robotics")
    scores = [
        {
            "dimension": name,
            "score": 0,
            "confidence": 0,
            "evidence_ids": [],
            "reason": "No evidence",
            "rubric_version": "rubric-v1",
        }
        for name in DIMENSION_NAMES
    ]
    test = training_row(
        "test",
        "m9_rule_teacher",
        [
            {"role": "system", "content": "fixture"},
            {
                "role": "user",
                "content": json.dumps(
                    {"idea": "factory equipment", "rubric": "rubric-v1", "evidence": []}
                ),
            },
            {"role": "assistant", "content": json.dumps({"scores": scores})},
        ],
    )

    def review(row):
        return {
            "example_id": row["id"],
            "content_sha256": row["content_sha256"],
            "reviewer_kind": "human",
            "reviewer": "reviewer",
            "note": "checked",
            "decision": "accepted",
            "reviewed_on": "2026-01-01",
            "attestation_ref": "record",
        }

    paths = {
        name: tmp_path / (name + ".jsonl") for name in ("train", "validation", "test")
    }
    for name, row in (("train", train), ("validation", validation), ("test", test)):
        paths[name].write_bytes(jsonl([row]))
    reviews = tmp_path / "reviews.jsonl"
    reviews.write_bytes(jsonl([review(train)]))
    binding = training_review_binding([train], reviews.read_bytes())
    run = tmp_path / "run.json"
    run.write_text(
        json.dumps(
            {
                "split_sha256": {
                    name: hashlib.sha256(path.read_bytes()).hexdigest()
                    for name, path in paths.items()
                },
                "training_review_binding": binding,
            }
        ),
        encoding="utf-8",
    )
    reviews.write_bytes(jsonl([review(train), review(test)]))
    predictions = tmp_path / "predictions.jsonl"
    predictions.write_bytes(
        jsonl([{"id": "test", "response": json.dumps({"scores": scores})}])
    )
    output = tmp_path / "report.json"
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "evaluate",
            "--examples",
            str(paths["test"]),
            "--train",
            str(paths["train"]),
            "--validation",
            str(paths["validation"]),
            "--reviews",
            str(reviews),
            "--predictions",
            str(predictions),
            "--training-run",
            str(run),
            "--model",
            "fixture",
            "--output",
            str(output),
        ],
    )
    module.main()
    assert (
        json.loads(output.read_text(encoding="utf-8"))["training_split_hashes_verified"]
        is True
    )
    output.unlink()
    reviews.write_bytes(
        jsonl([{**review(train), "note": "different review"}, review(test)])
    )
    with pytest.raises(ValueError, match="training reviews"):
        module.main()


def test_proposed_policy_contains_actual_scoring_checks(tmp_path):
    import re
    from pathlib import Path

    source = Path("rubrics/rubric-v1-draft-scoring.md").read_text(encoding="utf-8")
    policy = Path("rubrics/rubric-v1-proposed.md").read_text(encoding="utf-8")
    for name in DIMENSION_NAMES:
        source_row = next(
            line for line in source.splitlines() if line.startswith(f"| {name} |")
        )
        section = re.search(rf"(?ms)^## {name}\s*\n(.*?)(?=^## |\Z)", policy).group(1)
        pattern = r"([1-5])\s+`([^`]+)`:\s*([^;|\n]+)"

        def normalize(checks):
            return [(number, key) for number, key, _description in checks]

        assert normalize(re.findall(pattern, source_row)) == normalize(
            re.findall(pattern, section)
        )
    rubric = tmp_path / "policy.md"
    rubric.write_text(policy, encoding="utf-8")
    approval = tmp_path / "fixture-approval.json"
    approval.write_text(
        json.dumps(
            {
                "rubric_version": "rubric-v1",
                "rubric_sha256": hashlib.sha256(rubric.read_bytes()).hexdigest(),
                "reviewer_kind": "human",
                "reviewer": "test fixture",
                "reviewed_on": "2026-01-01",
                "decision": "approved",
                "attestation_ref": "fixture only",
            }
        ),
        encoding="utf-8",
    )
    assert validate_rubric_approval(rubric, approval)["rubric_version"] == "rubric-v1"
