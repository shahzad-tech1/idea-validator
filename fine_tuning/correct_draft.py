"""Write a corrected JSONL copy, leaving the original and reviews untouched."""

import argparse
import json
from hashlib import sha256
from pathlib import Path

from fine_tuning.dataset import canonical, jsonl, read_rows


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--id", required=True)
    parser.add_argument(
        "--answer", type=Path, required=True, help="corrected JSON answer file"
    )
    args = parser.parse_args()
    if args.output.exists():
        parser.error("output already exists; choose a new file")
    rows = read_rows(args.input)
    selected = [row for row in rows if row.get("id") == args.id]
    if len(selected) != 1:
        parser.error("example ID must identify exactly one row")
    row = selected[0]
    if (
        row.get("content_sha256")
        != sha256(canonical(row["messages"]).encode()).hexdigest()
    ):
        parser.error("input content hash does not match")
    answer = json.loads(args.answer.read_text(encoding="utf-8"))
    if not isinstance(answer, dict):
        parser.error("answer must be a JSON object")
    row["messages"][-1]["content"] = canonical(answer)
    row["content_sha256"] = sha256(canonical(row["messages"]).encode()).hexdigest()
    row["hand_checked"] = False
    row.pop("review_decision", None)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("xb") as stream:
        stream.write(jsonl(rows))


if __name__ == "__main__":
    main()
