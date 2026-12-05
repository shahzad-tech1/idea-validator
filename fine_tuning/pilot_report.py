"""Inspect a hosted-labeler journal offline, including incomplete and invalid runs."""

from __future__ import annotations

import argparse
import json
import math
from collections import Counter, defaultdict
from pathlib import Path

from fine_tuning.dataset import canonical
from fine_tuning.hosted_labeler import SPLITS, digest, validate_answer
from services.shared.schemas import ScoreRequest, ScoreResponse


def strict_json(data):
    def reject(value):
        raise ValueError(f"non-JSON constant: {value}")

    return json.loads(data, parse_constant=reject)


def inspect(data_dir: Path, run_dir: Path) -> dict:
    """Report observed responses only; never invoke the labeler or a provider."""
    binding = strict_json((run_dir / "binding.json").read_bytes())
    split = binding["split"]
    if split not in ("train", "validation", "test"):
        raise ValueError("unsupported journal split")
    raw_splits = {name: (data_dir / f"{name}.jsonl").read_bytes() for name in SPLITS}
    hashes = {name: digest(raw) for name, raw in raw_splits.items()}
    if hashes != binding.get("source_split_sha256") or digest(
        canonical(hashes).encode()
    ) != binding.get("source_dataset_sha256"):
        raise ValueError("source dataset does not match journal binding")
    rows = [
        strict_json(line) for line in raw_splits[split].splitlines() if line.strip()
    ]
    targets = [row for row in rows if row.get("origin") == "m9_rule_teacher"]
    if "selection" in binding:
        ids = binding["selection"].get("ids", [])
        if not 1 <= len(ids) <= 10 or len(set(ids)) != len(ids):
            raise ValueError("invalid pilot selection")
        selected = set(ids)
        targets = [row for row in targets if row["id"] in selected]
        if [row["id"] for row in targets] != ids:
            raise ValueError("pilot selection does not match source order")
    known_files = {
        f"{i:06d}.{kind}.json"
        for i in range(len(targets))
        for kind in ("request", "response")
    }
    unexpected = sorted(
        p.name
        for p in run_dir.glob("*.json")
        if p.name != "binding.json" and p.name not in known_files
    )
    if unexpected:
        raise ValueError(f"unexpected journal files: {unexpected}")

    counts = Counter()
    dimensions = defaultdict(Counter)
    sources = Counter()
    usage = {
        key: {"recorded_responses": 0, "sum": 0}
        for key in ("prompt_tokens", "completion_tokens", "total_tokens")
    }
    costs = []
    items = []
    confidence = []
    answers = set()
    score_vectors = set()
    for index, row in enumerate(targets):
        request_path = run_dir / f"{index:06d}.request.json"
        response_path = run_dir / f"{index:06d}.response.json"
        item = {"index": index, "example_id": row["id"]}
        if not request_path.exists():
            if response_path.exists():
                raise ValueError(f"orphan response: {response_path.name}")
            item["status"] = "not_requested"
            counts[item["status"]] += 1
            items.append(item)
            continue
        request = ScoreRequest.model_validate_json(row["messages"][1]["content"])
        saved = strict_json(request_path.read_bytes())
        try:
            payload = saved["payload"]
            if (
                payload["messages"][1]
                != {"role": "user", "content": row["messages"][1]["content"]}
                or payload["model"] != binding["model_version"]
            ):
                raise ValueError("request mismatch")
        except (KeyError, IndexError, TypeError) as exc:
            raise ValueError(f"invalid journal request: {request_path.name}") from exc
        if not response_path.exists():
            item["status"] = "uncertain"
            counts[item["status"]] += 1
            items.append(item)
            continue
        counts["responses"] += 1
        item["status"] = "response_recorded"
        item["response_file"] = response_path.name
        raw = response_path.read_bytes()
        item["response_sha256"] = digest(raw)
        item["envelope_json_valid"] = False
        item["answer_json_valid"] = None
        item["schema_valid"] = None
        item["labeler_valid"] = None
        item["issues"] = []
        try:
            envelope = strict_json(raw)
            if not isinstance(envelope, dict):
                raise ValueError("envelope is not an object")
            item["envelope_json_valid"] = True
        except (ValueError, UnicodeDecodeError) as exc:
            item["issues"].append(f"invalid envelope JSON: {exc}")
            items.append(item)
            continue
        recorded_usage = envelope.get("usage")
        if isinstance(recorded_usage, dict):
            for key, entry in usage.items():
                value = recorded_usage.get(key)
                if (
                    isinstance(value, int)
                    and not isinstance(value, bool)
                    and value >= 0
                ):
                    entry["recorded_responses"] += 1
                    entry["sum"] += value
            value = recorded_usage.get("cost")
            if (
                isinstance(value, (int, float))
                and not isinstance(value, bool)
                and math.isfinite(value)
                and value >= 0
            ):
                costs.append(
                    {
                        "index": index,
                        "amount": value,
                        "currency": recorded_usage.get("currency"),
                    }
                )
        try:
            content = envelope["choices"][0]["message"]["content"]
            answer = strict_json(content)
            item["answer_json_valid"] = True
        except (KeyError, IndexError, TypeError, ValueError) as exc:
            item["answer_json_valid"] = False
            item["issues"].append(f"invalid or missing answer JSON: {exc}")
            items.append(item)
            continue
        parsed = None
        try:
            parsed = ScoreResponse.model_validate(answer)
            item["schema_valid"] = True
        except (ValueError, TypeError) as exc:
            item["schema_valid"] = False
            item["issues"].append(f"original schema validation failed: {exc}")
        try:
            converted = validate_answer(
                raw,
                request,
                binding["model_version"],
                check_model=binding.get("provider") != "together",
            )
            item["labeler_valid"] = True
            if parsed is None:
                parsed = ScoreResponse.model_validate_json(converted)
        except (ValueError, TypeError, KeyError, IndexError) as exc:
            item["labeler_valid"] = False
            item["issues"].append(f"labeler validation failed: {exc}")
        if parsed is None:
            items.append(item)
            continue
        answers.add(canonical(answer))
        score_vectors.add(tuple(sorted((s.dimension, s.score) for s in parsed.scores)))
        known = {e.evidence_id for e in request.evidence}
        item["grounding"] = {
            "unknown_evidence_ids": sorted(
                {
                    eid
                    for score in parsed.scores
                    for eid in score.evidence_ids
                    if eid not in known
                }
            ),
            "positive_confidence_without_citations": sum(
                s.confidence > 0 and not s.evidence_ids for s in parsed.scores
            ),
            "zero_confidence_inconsistent": sum(
                s.confidence == 0 and (bool(s.evidence_ids) or s.score != 0)
                for s in parsed.scores
            ),
        }
        for evidence in request.evidence:
            sources[evidence.source] += 1
        for score in parsed.scores:
            if not math.isfinite(score.confidence) or not math.isfinite(score.score):
                continue
            confidence.append(score.confidence)
            d = dimensions[score.dimension]
            d["scores"] += 1
            d[f"score:{score.score:g}"] += 1
            if score.confidence == 0 and not score.evidence_ids and score.score == 0:
                d["abstentions"] += 1
        items.append(item)
    for entry in usage.values():
        if not entry["recorded_responses"]:
            entry["sum"] = None
    validity = {
        key: {
            "valid": sum(item.get(key) is True for item in items),
            "invalid": sum(item.get(key) is False for item in items),
            "not_checked": sum(
                item.get("status") == "response_recorded" and item.get(key) is None
                for item in items
            ),
        }
        for key in (
            "envelope_json_valid",
            "answer_json_valid",
            "schema_valid",
            "labeler_valid",
        )
    }
    grounding = {
        key: sum(
            len(item["grounding"][key])
            if key == "unknown_evidence_ids"
            else item["grounding"][key]
            for item in items
            if "grounding" in item
        )
        for key in (
            "unknown_evidence_ids",
            "positive_confidence_without_citations",
            "zero_confidence_inconsistent",
        )
    }
    return {
        "split": split,
        "source_dataset_sha256": binding["source_dataset_sha256"],
        "model_version": binding["model_version"],
        "targets": len(targets),
        "counts": {
            key: counts[key] for key in ("responses", "uncertain", "not_requested")
        },
        "validity": validity,
        "grounding_findings": grounding,
        "usage": usage,
        "recorded_costs": costs,
        "confidence": {
            "count": len(confidence),
            "mean": sum(confidence) / len(confidence) if confidence else None,
            "min": min(confidence) if confidence else None,
            "max": max(confidence) if confidence else None,
            "distribution": dict(sorted(Counter(str(c) for c in confidence).items())),
            "outside_proposed_tiers": sum(
                c not in (0, 0.2, 0.4, 0.6) for c in confidence
            ),
        },
        "diversity": {
            "distinct_answers": len(answers),
            "distinct_score_vectors": len(score_vectors),
        },
        "dimensions": {
            key: dict(sorted(value.items()))
            for key, value in sorted(dimensions.items())
        },
        "evidence_sources": dict(sorted(sources.items())),
        "items": items,
        "limitations": [
            "Citation membership is mechanical and does not establish semantic support or review.",
            "Confidence tiers and citation checks do not verify assessed-check counts or semantic support.",
            "Usage and costs include only recorded response fields; missing data and uncertain requests are not zero.",
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--data-dir",
        type=Path,
        required=True,
        help="original source dataset for this journal",
    )
    parser.add_argument(
        "--run-dir", type=Path, required=True, help="hosted labeler journal"
    )
    parser.add_argument(
        "--output", type=Path, help="new JSON report file; default stdout"
    )
    parser.add_argument("--input-usd-per-million", type=float)
    parser.add_argument("--output-usd-per-million", type=float)
    args = parser.parse_args()
    result = inspect(args.data_dir, args.run_dir)
    prices = (args.input_usd_per_million, args.output_usd_per_million)
    if any(x is not None for x in prices):
        if any(x is None or not math.isfinite(x) or x < 0 for x in prices):
            parser.error("provide two finite nonnegative USD rates")
        usage = result["usage"]
        count = result["counts"]["responses"]
        if count and all(
            usage[k]["recorded_responses"] == count
            for k in ("prompt_tokens", "completion_tokens")
        ):
            result["calculated_cost_usd"] = (
                usage["prompt_tokens"]["sum"] * prices[0]
                + usage["completion_tokens"]["sum"] * prices[1]
            ) / 1_000_000
            result["cost_note"] = (
                "Calculated from provider-reported usage and supplied rates; excludes unrecorded and uncertain requests."
            )
    report = (
        json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False) + "\n"
    ).encode("utf-8")
    if args.output:
        with args.output.open("xb") as stream:
            stream.write(report)
    else:
        print(report.decode("utf-8"), end="")


if __name__ == "__main__":
    main()
