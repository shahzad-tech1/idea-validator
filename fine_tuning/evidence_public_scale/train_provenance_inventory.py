"""Inventory train evidence and previously documented YC source gaps offline."""

import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def read_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_bytes().splitlines() if line.strip()]


def inventory(train: Path, manifest: Path, assessment: Path, context: Path) -> dict:
    raw = train.read_bytes()
    expected = json.loads(manifest.read_text(encoding="utf-8"))["split_sha256"]["train"]
    if sha(raw) != expected:
        raise ValueError("train file does not match manifest")
    decisions = {}
    for entry in read_jsonl(assessment):
        if entry["disposition"] == "excluded":
            decisions[entry["train_example_id"]] = entry
    for entry in read_jsonl(context):
        if entry["disposition"] == "excluded_restored_v2":
            decisions[entry["train_example_id"]] = entry
    counts: Counter[str] = Counter()
    gaps = []
    scorer_rows = 0
    seen = set()
    for row in read_jsonl(train):
        if row.get("origin") != "m9_rule_teacher":
            continue
        scorer_rows += 1
        for evidence in json.loads(row["messages"][1]["content"]).get("evidence", []):
            source = evidence.get("source", "unknown")
            counts[source] += 1
            if source != "yc":
                continue
            decision = decisions.get(row["id"])
            if not decision or row["id"] in seen:
                raise ValueError(f"missing or duplicate YC gap decision: {row['id']}")
            expected_content = decision.get(
                "restored_content_sha256", decision.get("original_content_sha256")
            )
            if (
                row["content_sha256"] != expected_content
                or evidence.get("url") != decision["company_url"]
            ):
                raise ValueError(f"YC gap no longer matches decision: {row['id']}")
            seen.add(row["id"])
            gaps.append(
                {
                    "example_id": row["id"],
                    "content_sha256": row["content_sha256"],
                    "evidence_id": evidence["evidence_id"],
                    "url": evidence["url"],
                    "reason": decision["reason"],
                }
            )
    return {
        "train_sha256": sha(raw),
        "assessment_sha256": sha(assessment.read_bytes()),
        "context_assessment_sha256": sha(context.read_bytes()),
        "scorer_rows": scorer_rows,
        "evidence_records_by_source": dict(sorted(counts.items())),
        "unverified_original_yc_listing_evidence": gaps,
        "limitations": "Source categories do not verify quotes, relevance, truth or labels. "
        "Gap reasons are prior agent assessments, not human reviews. This reads train only; "
        "it does not assess semantic or cross-site heldout overlap.",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    here = Path(__file__).parent / "yc_alternative"
    result = inventory(
        args.data_dir / "train.jsonl",
        args.data_dir / "manifest.json",
        here / "assessment-v3.jsonl",
        here / "context-assessment-v4.jsonl",
    )
    with args.output.open("x", encoding="utf-8", newline="\n") as out:
        json.dump(result, out, indent=2, ensure_ascii=True)
        out.write("\n")


if __name__ == "__main__":
    main()
