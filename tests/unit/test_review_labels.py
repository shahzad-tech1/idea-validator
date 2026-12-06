import copy
import json
from pathlib import Path

import pytest

from eval.review_labels import (
    ENCODING_ID,
    EXPORTED_QUOTE,
    FROZEN_QUOTE,
    evaluate,
    load_json,
)


@pytest.fixture
def sample():
    frozen = [
        {
            "case": case,
            "completed": {
                "results": [
                    {
                        "evidence_id": f"{case}-{rank}",
                        "quote": f"quote {rank}",
                        "source": "test",
                        "url": f"https://example.org/{case}/{rank}",
                    }
                    for rank in range(1, count + 1)
                ]
            },
        }
        for case, count in (
            ("short", 2),
            ("empty", 0),
            ("long", 7),
            ("other", 0),
            ("fifth", 0),
            ("sixth", 0),
        )
    ]
    reviews = []
    for name in ("reviewer-ali", "shahzad"):
        reviews.append(
            {
                "reviewer": name,
                "labels": {
                    hit["evidence_id"]: {
                        **hit,
                        "case": case["case"],
                        "rank": rank,
                        "reviewer": name,
                        "label": "relevant",
                    }
                    for case in frozen
                    for rank, hit in enumerate(case["completed"]["results"], 1)
                },
            }
        )
    return frozen, reviews


def test_missing_retrieval_ranks_have_fixed_denominator(sample):
    result = evaluate(*sample)
    reviewer = result["reviewers"]["reviewer-ali"]
    short = reviewer["per_query"][0]["cutoffs"]
    assert short["5"]["strict_precision"] == 2 / 5
    assert short["10"]["strict_precision"] == 2 / 10
    assert short["5"]["conditional_available_returned_precision"] == 1
    assert reviewer["aggregate"]["5"]["strict_macro_precision"] == 7 / 30
    assert reviewer["aggregate"]["10"]["strict_macro_precision"] == 9 / 60
    assert (
        reviewer["aggregate"]["5"]["conditional_micro_available_returned_precision"]
        == 1
    )
    assert reviewer["aggregate"]["5"]["conditional_macro_query_count"] == 2


def test_zero_hits_are_zero_strict_and_undefined_conditional(sample):
    result = evaluate(*sample)
    empty = result["reviewers"]["shahzad"]["per_query"][1]
    assert "empty" in result["zero_hit_cases"]
    for value in empty["cutoffs"].values():
        assert value["strict_precision"] == 0
        assert value["conditional_available_returned_precision"] is None


@pytest.mark.parametrize(
    "field,value,error",
    [
        ("rank", 2, "case/rank mismatch"),
        ("rank", True, "case/rank mismatch"),
        ("case", "wrong", "case/rank mismatch"),
        ("quote", "changed", "quote mismatch"),
        ("label", "unknown", "invalid label"),
        ("label", None, "invalid label"),
        ("reviewer", "someone else", "reviewer mismatch"),
        ("url", "changed", "url mismatch"),
        ("source", "changed", "source mismatch"),
    ],
)
def test_invalid_annotation_fails(sample, field, value, error):
    frozen, reviews = sample
    reviews[0]["labels"]["short-1"][field] = value
    with pytest.raises(ValueError, match=error):
        evaluate(frozen, reviews)


def test_mismatched_id_fails_even_if_card_or_quote_matches(sample):
    frozen, reviews = sample
    reviews[0]["labels"]["wrong-id"] = reviews[0]["labels"].pop("short-1")
    with pytest.raises(ValueError, match="mismatched evidence IDs"):
        evaluate(frozen, reviews)


def test_incomplete_review_is_not_treated_as_nonrelevant(sample):
    frozen, reviews = sample
    del reviews[0]["labels"]["short-1"]
    with pytest.raises(ValueError, match="incomplete review"):
        evaluate(frozen, reviews)


def test_three_category_agreement_and_unresolved_disagreement(sample):
    frozen, reviews = sample
    reviews[0]["labels"]["short-1"]["label"] = "context"
    reviews[1]["labels"]["short-1"]["label"] = "irrelevant"
    result = evaluate(frozen, reviews)
    agreement = result["agreement"]
    assert agreement["raw_agreement"] == 8 / 9
    assert agreement["expected_chance_agreement"] == 64 / 81
    assert agreement["cohen_kappa"] == pytest.approx(8 / 17)
    assert agreement["confusion_matrix"]["context"]["irrelevant"] == 1
    assert result["disagreements"][0]["status"] == "unresolved"
    assert result["adjudicated"] is False
    assert result["provenance"]["strict_independence_established"] is False


def test_context_and_irrelevant_both_count_as_nonrelevant(sample):
    frozen, reviews = sample
    reviews[0]["labels"]["short-1"]["label"] = "context"
    reviews[0]["labels"]["short-2"]["label"] = "irrelevant"
    result = evaluate(frozen, reviews)
    assert (
        result["reviewers"]["reviewer-ali"]["per_query"][0]["cutoffs"]["5"][
            "strict_precision"
        ]
        == 0
    )


def test_kappa_undefined_for_single_category(sample):
    assert evaluate(*sample)["agreement"]["cohen_kappa"] is None


def test_no_returned_items_anywhere(sample):
    frozen, reviews = sample
    for case in frozen:
        case["completed"]["results"] = []
    for review in reviews:
        review["labels"] = {}
    result = evaluate(frozen, reviews)
    assert result["agreement"]["raw_agreement"] is None
    assert result["agreement"]["cohen_kappa"] is None
    assert (
        result["reviewers"]["shahzad"]["aggregate"]["5"]["strict_macro_precision"] == 0
    )
    assert (
        result["reviewers"]["shahzad"]["aggregate"]["5"][
            "conditional_micro_available_returned_precision"
        ]
        is None
    )


def test_known_encoding_exception_is_explicit_and_narrow(sample):
    frozen, reviews = sample
    frozen[0]["case"] = "passwords"
    frozen[0]["completed"]["results"][1].update(
        evidence_id=ENCODING_ID, quote=FROZEN_QUOTE
    )
    for review in reviews:
        review["labels"]["short-1"]["case"] = "passwords"
        row = review["labels"].pop("short-2")
        row.update(case="passwords", quote=FROZEN_QUOTE)
        review["labels"][ENCODING_ID] = row
    reviews[1]["labels"][ENCODING_ID]["quote"] = EXPORTED_QUOTE
    with pytest.raises(ValueError, match="quote mismatch"):
        evaluate(frozen, reviews)
    result = evaluate(frozen, reviews, allow_known_quote_encoding=True)
    assert len(result["validation"]["quote_encoding_exceptions"]) == 1
    reviews[1]["labels"][ENCODING_ID]["quote"] += "changed"
    with pytest.raises(ValueError, match="quote mismatch"):
        evaluate(frozen, reviews, allow_known_quote_encoding=True)


def test_duplicate_json_keys_rejected(tmp_path):
    path = tmp_path / "duplicate.json"
    path.write_text('{"labels": {"same": 1, "same": 2}}', encoding="utf-8")
    with pytest.raises(ValueError, match="duplicate JSON key"):
        load_json(path)


def test_evaluation_is_deterministic_and_does_not_mutate_inputs(sample):
    original = copy.deepcopy(sample)
    assert evaluate(*sample) == evaluate(*sample)
    assert sample == original


def test_submission_numbers_recomputed_from_recorded_paired_labels():
    root = Path(__file__).resolve().parents[2]
    result = load_json(root / "docs/submission/final/retrieval-review-results.json")
    frozen = load_json(root / "docs/reports/retrieval/six-idea-results.json")
    reviews = []
    for name in result["agreement"]["reviewer_order"]:
        labels = {}
        for pair in result["paired_labels"]:
            hit = next(c for c in frozen if c["case"] == pair["case"])["completed"][
                "results"
            ][pair["rank"] - 1]
            labels[pair["evidence_id"]] = {
                **hit,
                "case": pair["case"],
                "rank": pair["rank"],
                "reviewer": name,
                "label": pair["labels"][name],
            }
        reviews.append({"reviewer": name, "labels": labels})
    computed = evaluate(frozen, reviews)
    assert computed["reviewers"] == result["reviewers"]
    assert computed["agreement"] == result["agreement"]
    assert result["agreement"]["agreed"] == 19
    assert result["agreement"]["total"] == 20
    # Marginals: Ali (5, 13, 2), Shahzad (4, 14, 2); Pe = 206/400.
    assert result["agreement"]["expected_chance_agreement"] == 206 / 400
    assert result["agreement"]["cohen_kappa"] == pytest.approx(87 / 97)
    assert result["zero_hit_cases"] == ["solar", "unsupported"]
    assert [(d["case"], d["rank"]) for d in result["disagreements"]] == [("health", 5)]
    assert len(result["validation"]["quote_encoding_exceptions"]) == 1
    json.dumps(result, allow_nan=False)
