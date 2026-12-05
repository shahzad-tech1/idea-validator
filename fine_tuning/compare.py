"""Compare evaluations produced from the same held-out split."""

import json
import re
from argparse import ArgumentParser
from pathlib import Path


def validate_reports(results: dict) -> None:
    required = (
        "examples_sha256",
        "metric",
        "total",
        "rubric_version",
        "evaluation_mode",
        "evaluation_config",
        "reviews_sha256",
        "train_sha256",
        "validation_sha256",
    )
    if set(results) != {"base", "finetuned", "hosted"}:
        raise ValueError("base, finetuned and hosted evaluations are required")
    if any(any(key not in report for key in required) for report in results.values()):
        raise ValueError("evaluation report lacks compatibility metadata")
    for report in results.values():
        prediction_hash = report.get("predictions_sha256")
        if not isinstance(prediction_hash, str) or not re.fullmatch(
            r"[0-9a-f]{64}", prediction_hash
        ):
            raise ValueError("valid prediction hash is required")
        if not isinstance(report["examples_sha256"], str) or not re.fullmatch(
            r"[0-9a-f]{64}", report["examples_sha256"]
        ):
            raise ValueError("valid example hash is required")
        review_hash = report["reviews_sha256"]
        if review_hash is not None and (
            not isinstance(review_hash, str)
            or not re.fullmatch(r"[0-9a-f]{64}", review_hash)
        ):
            raise ValueError("invalid review hash")
        if report["evaluation_mode"] == "human_reviewed_test" and review_hash is None:
            raise ValueError("review hash is required for reviewed evaluation")
        for key in ("train_sha256", "validation_sha256"):
            value = report[key]
            if value is not None and (
                not isinstance(value, str) or not re.fullmatch(r"[0-9a-f]{64}", value)
            ):
                raise ValueError(f"invalid {key}")
            if report["evaluation_mode"] == "human_reviewed_test" and value is None:
                raise ValueError(f"{key} is required for reviewed evaluation")
        if (
            not all(
                isinstance(report[key], str) and report[key].strip()
                for key in ("metric", "rubric_version", "evaluation_config")
            )
            or type(report["total"]) is not int
            or report["total"] < 1
        ):
            raise ValueError("evaluation compatibility metadata must be known")
    if (
        len({tuple(report[key] for key in required) for report in results.values()})
        != 1
    ):
        raise ValueError(
            "evaluations must use the same examples, rubric, reviews and configuration"
        )
    if any(
        report["evaluation_mode"] not in {"human_reviewed_test", "unofficial_draft"}
        for report in results.values()
    ):
        raise ValueError("unknown evaluation mode")
    tuned = results["finetuned"]
    if tuned["evaluation_mode"] == "human_reviewed_test":
        run_hash = tuned.get("training_run_sha256")
        if (
            tuned.get("training_split_hashes_verified") is not True
            or not isinstance(run_hash, str)
            or not re.fullmatch(r"[0-9a-f]{64}", run_hash)
        ):
            raise ValueError(
                "reviewed tuned evaluation requires verified training run split hashes"
            )


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    for name in ("base", "finetuned", "hosted"):
        parser.add_argument(f"--{name}", type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        parser.error("output exists; choose a new file")
    results = {
        name: json.loads(getattr(args, name).read_text(encoding="utf-8"))
        for name in ("base", "finetuned", "hosted")
    }
    validate_reports(results)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(results, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
