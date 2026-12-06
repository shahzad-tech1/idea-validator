"""Evaluate recorded responses. Citation membership is not proof of entailment."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path

from pydantic import ValidationError

from fine_tuning.dataset import (
    SCORER_ORIGINS,
    apply_reviews,
    canonical,
    validate_splits,
)
from fine_tuning.train import training_review_binding, validate_rows
from services.shared.schemas import DIMENSION_NAMES, ScoreResponse


def _reject_json_constant(value: str) -> None:
    raise ValueError(f"invalid JSON constant: {value}")


def _ids(rows: list[dict]) -> set[str]:
    ids = [r.get("id") for r in rows]
    if any(not isinstance(i, str) or not i for i in ids) or len(set(ids)) != len(ids):
        raise ValueError("missing or duplicate example ID")
    return set(ids)


def verify_training_run(recorded: dict, expected: dict, binding: dict) -> None:
    if (
        any(not value for value in expected.values())
        or recorded.get("split_sha256") != expected
    ):
        raise ValueError("training run split hashes do not match evaluation inputs")
    if recorded.get("training_review_binding") != binding:
        raise ValueError("training run accepted rows or training reviews do not match")


def validate_evaluation_inputs(
    examples: list[dict], reviews: Path, train: list[dict], validation: list[dict]
) -> None:
    """Require disjoint IDs and content, and a content-bound review for each test row.

    Review records are attestations, not independent proof of human review.
    The caller supplies the actual training and validation splits used for training.
    """
    test_ids = _ids(examples)
    if (
        not examples
        or not train
        or not validation
        or test_ids & (_ids(train) | _ids(validation))
    ):
        raise ValueError(
            "test examples must be nonempty and disjoint from train and validation"
        )
    copies = {
        name: [dict(row, hand_checked=False) for row in rows]
        for name, rows in (
            ("train", train),
            ("validation", validation),
            ("test", examples),
        )
    }
    validate_splits(copies)
    if any(row.get("origin") not in SCORER_ORIGINS for row in copies["test"]):
        raise ValueError("official test must contain scorer examples")
    validate_rows({"test": copies["test"]})
    if not reviews.is_file():
        raise ValueError("every test example requires an accepted human review")
    apply_reviews([row for rows in copies.values() for row in rows], reviews, "human")
    if not all(row["hand_checked"] for row in copies["test"]):
        raise ValueError("every test example requires an accepted human review")


def evaluate(
    examples: list[dict],
    predictions: list[dict],
    *,
    unofficial: bool = False,
    reviews: Path | None = None,
    train: list[dict] | None = None,
    validation: list[dict] | None = None,
) -> dict:
    if not unofficial:
        if reviews is None or train is None or validation is None:
            raise ValueError(
                "official evaluation requires test reviews and train and validation splits"
            )
        validate_evaluation_inputs(examples, reviews, train, validation)
    expected = {row["id"]: row for row in examples}
    _ids(examples)
    _ids(predictions)
    actual = {row["id"]: row for row in predictions}
    if not expected or set(expected) != set(actual):
        raise ValueError("predictions must cover the held-out split exactly")
    correct = invalid = schema_valid = citations_valid = score_n = score_equal = 0
    confidence_error = abstain_equal = score_error = within_one = 0
    confidence_n = 0
    missing_citations = 0
    missing_by_dimension = dict.fromkeys(DIMENSION_NAMES, 0)
    assessed_by_dimension = dict.fromkeys(DIMENSION_NAMES, 0)
    missed_by_dimension = dict.fromkeys(DIMENSION_NAMES, 0)
    missed_invalid = missed_abstained = invalid_references = 0
    cited_ids = real_cited_ids = scored_dimensions = 0
    measurements = {"latency_ms": [], "cost_usd": []}
    for prediction in predictions:
        for name, values in measurements.items():
            value = prediction.get(name)
            if value is not None:
                if (
                    isinstance(value, bool)
                    or not isinstance(value, (int, float))
                    or not math.isfinite(value)
                    or value < 0
                ):
                    raise ValueError(
                        f"{name} must be a finite nonnegative number or null"
                    )
                values.append(value)
    for key, example in expected.items():
        target = json.loads(example["messages"][-1]["content"])
        gold_by_name = None
        try:
            gold = ScoreResponse.model_validate(target)
            gold_by_name = {s.dimension: s for s in gold.scores}
            if len(gold.scores) != 6 or set(gold_by_name) != set(DIMENSION_NAMES):
                gold_by_name = None
        except (ValidationError, ValueError, TypeError):
            pass
        if gold_by_name is None:
            invalid_references += 1
            assessed = []
        else:
            assessed = [
                name for name, score in gold_by_name.items() if score.confidence > 0
            ]
            for name in assessed:
                assessed_by_dimension[name] += 1
        try:
            response = json.loads(
                actual[key]["response"], parse_constant=_reject_json_constant
            )
        except (ValueError, TypeError, KeyError):
            invalid += 1
            missed_invalid += len(assessed)
            for name in assessed:
                missed_by_dimension[name] += 1
            continue
        correct += canonical(response) == canonical(target)
        try:
            parsed = ScoreResponse.model_validate(response)
            names = [s.dimension for s in parsed.scores]
            if len(names) != 6 or set(names) != set(DIMENSION_NAMES):
                raise ValueError("prediction must contain six dimensions")
            payload = json.loads(example["messages"][-2]["content"])
            supplied = {e["evidence_id"] for e in payload.get("evidence", [])}
        except (ValidationError, ValueError, KeyError, TypeError):
            missed_invalid += len(assessed)
            for name in assessed:
                missed_by_dimension[name] += 1
            continue
        schema_valid += 1
        scored_dimensions += sum(s.confidence > 0 for s in parsed.scores)
        for score in parsed.scores:
            cited_ids += len(score.evidence_ids)
            real_cited_ids += sum(
                evidence_id in supplied for evidence_id in score.evidence_ids
            )
        citations_valid += all(
            set(s.evidence_ids) <= supplied
            and (s.confidence == 0 or bool(s.evidence_ids))
            for s in parsed.scores
        )
        for score in parsed.scores:
            if score.confidence > 0 and not score.evidence_ids:
                missing_citations += 1
                missing_by_dimension[score.dimension] += 1
        if gold_by_name is None:
            continue
        for score in parsed.scores:
            ref = gold_by_name[score.dimension]
            # A zero score with zero confidence is an abstention sentinel, not
            # a measured quality score. Compare numbers only when both assess.
            if score.confidence > 0 and ref.confidence > 0:
                score_n += 1
                score_equal += score.score == ref.score
                error = abs(score.score - ref.score)
                score_error += error
                within_one += error <= 1
            elif ref.confidence > 0:
                missed_abstained += 1
                missed_by_dimension[score.dimension] += 1
            confidence_n += 1
            confidence_error += abs(score.confidence - ref.confidence)
            abstain_equal += (score.confidence == 0) == (ref.confidence == 0)
    return {
        "metric": "exact_structured_match",
        "total": len(expected),
        "correct": correct,
        "invalid_json": invalid,
        "accuracy": correct / len(expected),
        "valid_json_rate": (len(expected) - invalid) / len(expected),
        "schema_valid": schema_valid,
        "citation_membership_valid": citations_valid,
        "valid_citation_rate": citations_valid / len(expected),
        "citation_rate_denominator": "all predictions; invalid JSON and schema count as failures",
        "real_evidence_id_percentage": 100 * real_cited_ids / cited_ids
        if cited_ids
        else None,
        "real_evidence_id_count": real_cited_ids,
        "cited_evidence_id_count": cited_ids,
        "real_evidence_id_method": "percentage of cited ID occurrences in schema-valid responses present in the supplied evidence; duplicates count separately; not proof of entailment",
        "missing_citations_positive_confidence": missing_citations,
        "missing_citations_by_dimension": missing_by_dimension,
        "dimension_score_exact_agreement": score_equal / score_n if score_n else None,
        "score_mean_absolute_error": score_error / score_n if score_n else None,
        "score_within_one_rate": within_one / score_n if score_n else None,
        "dimension_comparisons": score_n,
        "assessed_reference_dimensions": sum(assessed_by_dimension.values()),
        "assessed_reference_by_dimension": assessed_by_dimension,
        "assessed_reference_coverage": (
            score_n / sum(assessed_by_dimension.values())
            if sum(assessed_by_dimension.values())
            else None
        ),
        "missed_assessments": missed_invalid + missed_abstained,
        "missed_assessments_invalid_prediction": missed_invalid,
        "missed_assessments_abstained": missed_abstained,
        "missed_assessments_by_dimension": missed_by_dimension,
        "invalid_scorer_references": invalid_references,
        "coverage_method": "positive-confidence predictions on assessed references; citation validity reported separately",
        "confidence_mean_absolute_error": confidence_error / confidence_n
        if confidence_n
        else None,
        "abstention_agreement": abstain_equal / confidence_n if confidence_n else None,
        "evaluation_mode": "unofficial_draft" if unofficial else "human_reviewed_test",
        "mean_latency_ms": sum(measurements["latency_ms"]) / len(expected)
        if len(measurements["latency_ms"]) == len(expected)
        else None,
        "total_cost_usd": sum(measurements["cost_usd"])
        if len(measurements["cost_usd"]) == len(expected)
        else None,
        "cost_per_score_usd": (
            sum(measurements["cost_usd"]) / scored_dimensions
            if len(measurements["cost_usd"]) == len(expected) and scored_dimensions
            else None
        ),
        "scored_dimensions": scored_dimensions,
        "cost_per_score_method": "total cost of all predictions divided by positive-confidence dimensions in schema-valid responses; requires complete cost measurements",
        "measurement_counts": {
            name: len(values) for name, values in measurements.items()
        },
        "method": "citation membership and nonempty citations for positive confidence; no semantic entailment or factual verification",
        "evaluation_config": "score-response-v6-strict-json-independent-validity",
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    for name in ("examples", "predictions", "output"):
        parser.add_argument(f"--{name}", type=Path, required=True)
    for name in ("reviews", "train", "validation"):
        parser.add_argument(f"--{name}", type=Path)
    parser.add_argument(
        "--training-run", type=Path, help="tuned model run.json to bind split hashes"
    )
    parser.add_argument("--unofficial", action="store_true")
    parser.add_argument("--model", required=True)
    args = parser.parse_args()
    if args.output.exists():
        parser.error("output exists; choose a new file")
    review_data = args.reviews.read_bytes() if args.reviews else None
    data = {
        name: getattr(args, name).read_bytes() if getattr(args, name) else None
        for name in ("examples", "predictions", "train", "validation")
    }

    def rows(name: str) -> list[dict] | None:
        return (
            [json.loads(line) for line in data[name].decode("utf-8").splitlines()]
            if data[name] is not None
            else None
        )

    examples = rows("examples")
    train = rows("train")
    result = evaluate(
        examples,
        rows("predictions"),
        unofficial=args.unofficial,
        reviews=args.reviews,
        train=train,
        validation=rows("validation"),
    )
    rubrics = {r.get("rubric_version") for r in examples}
    if len(rubrics) != 1 or None in rubrics:
        raise ValueError("examples must specify one rubric version")
    result.update(
        model=args.model,
        rubric_version=rubrics.pop(),
        examples_sha256=hashlib.sha256(data["examples"]).hexdigest(),
        predictions_sha256=hashlib.sha256(data["predictions"]).hexdigest(),
        train_sha256=hashlib.sha256(data["train"]).hexdigest()
        if data["train"] is not None
        else None,
        validation_sha256=hashlib.sha256(data["validation"]).hexdigest()
        if data["validation"] is not None
        else None,
        reviews_sha256=hashlib.sha256(review_data).hexdigest()
        if review_data is not None
        else None,
    )
    if args.reviews and args.reviews.read_bytes() != review_data:
        raise ValueError("reviews changed during evaluation")
    if args.training_run:
        if args.train is None or review_data is None:
            raise ValueError("training run verification requires train and reviews")
        recorded = json.loads(args.training_run.read_text(encoding="utf-8"))
        expected = {
            "train": result["train_sha256"],
            "validation": result["validation_sha256"],
            "test": result["examples_sha256"],
        }
        binding = training_review_binding(train, review_data)
        verify_training_run(recorded, expected, binding)
        result["training_run_sha256"] = hashlib.sha256(
            args.training_run.read_bytes()
        ).hexdigest()
        result["training_split_hashes_verified"] = True
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
