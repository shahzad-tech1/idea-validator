"""CLI for creating a reproducible, reviewable M10t JSONL dataset."""

from argparse import ArgumentParser
from pathlib import Path

from fine_tuning.dataset import write_dataset



if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path("fine_tuning/data/train.jsonl"))
    parser.add_argument("--count", type=int, default=300)
    parser.add_argument("--hand-checked", type=int, default=60)
    args = parser.parse_args()
    write_dataset(args.output, args.count, args.hand_checked)
    print(f"wrote {args.count} examples to {args.output}")
