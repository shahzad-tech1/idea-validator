"""Export drafts for human inspection without creating attestations."""

import argparse
import json
from pathlib import Path

from fine_tuning.dataset import jsonl, load_reviewed_splits


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir", type=Path, default=Path("fine_tuning/data"))
    parser.add_argument("--reviews", type=Path, default=Path("fine_tuning/reviews/human.jsonl"))
    parser.add_argument("--split", choices=("train", "validation", "test"), required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        parser.error("output exists; choose a new file")
    splits, _ = load_reviewed_splits(args.data_dir, args.reviews)
    exported = [{"example_id": row["id"], "content_sha256": row["content_sha256"],
                 "origin": row["origin"], "input": json.loads(row["messages"][1]["content"]),
                 "proposed_answer": json.loads(row["messages"][-1]["content"]),
                 "reviewed": row["hand_checked"]} for row in splits[args.split]]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_bytes(jsonl(exported))


if __name__ == "__main__":
    main()
