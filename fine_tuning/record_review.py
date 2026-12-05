"""Record one actual human decision against a validated split, offline."""

import argparse
import json
from datetime import date
from pathlib import Path

from fine_tuning.dataset import jsonl, load_reviewed_splits, read_rows
from fine_tuning.export_reviews import export


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, required=True)
    parser.add_argument(
        "--reviews", type=Path, required=True, help="current review file; may be absent"
    )
    parser.add_argument(
        "--output", type=Path, required=True, help="new complete review file"
    )
    parser.add_argument(
        "--split", choices=("train", "validation", "test"), required=True
    )
    selection = parser.add_mutually_exclusive_group(required=True)
    selection.add_argument("--id")
    selection.add_argument(
        "--packet", type=Path, help="JSONL packet exported for this split"
    )
    args = parser.parse_args()
    splits, _ = load_reviewed_splits(args.data_dir, args.reviews)
    by_id = {r["id"]: r for r in splits[args.split]}
    packet = (
        read_rows(args.packet)
        if args.packet
        else [{"example_id": args.id, "split": args.split}]
    )
    selected = []
    seen = set()
    for item in packet:
        key = item.get("example_id")
        if item.get("split") != args.split or key not in by_id or key in seen:
            parser.error("packet contains a wrong split, unknown or duplicate ID")
        row = by_id[key]
        if args.packet and item.get("content_sha256") != row["content_sha256"]:
            parser.error("packet contains a stale content hash")
        if row.get("review_decision"):
            parser.error(
                "example already has a decision; archive and remove the old record first"
            )
        selected.append(row)
        seen.add(key)
    records = read_rows(args.reviews) if args.reviews.exists() else []
    added = 0
    for row in selected:
        print(json.dumps(export([row], args.split)[0], indent=2, ensure_ascii=False))
        decision = input("Decision (accepted/rejected/correct/defer): ").strip().lower()
        if decision in ("defer", "correct"):
            print(
                "No review recorded."
                + (
                    " Use correct_draft and review the new hash."
                    if decision == "correct"
                    else ""
                )
            )
            continue
        if decision not in ("accepted", "rejected"):
            parser.error("decision must be accepted, rejected, correct, or defer")
        reviewer = input("Actual reviewer: ").strip()
        reviewed_on = input("Actual review date (YYYY-MM-DD): ").strip()
        note = input("Reason for decision: ").strip()
        attestation = input("Reference to actual attestation: ").strip()
        try:
            date.fromisoformat(reviewed_on)
        except ValueError:
            parser.error("invalid review date")
        if not all((reviewer, note, attestation)):
            parser.error("reviewer, reason and attestation are required")
        records.append(
            {
                "example_id": row["id"],
                "content_sha256": row["content_sha256"],
                "reviewer_kind": "human",
                "reviewer": reviewer,
                "note": note,
                "decision": decision,
                "reviewed_on": reviewed_on,
                "attestation_ref": attestation,
            }
        )
        added += 1
    if not added:
        print("No review file written.")
        return
    args.output.parent.mkdir(parents=True, exist_ok=True)
    try:
        with args.output.open("xb") as stream:
            stream.write(jsonl(records))
    except FileExistsError:
        parser.error("output exists; choose a new file")
    print(f"Wrote {args.output}; use it as --reviews for the next decision.")


if __name__ == "__main__":
    main()
