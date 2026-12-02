"""Write a comparison table from externally observed evaluation metrics."""

from __future__ import annotations

import json
from argparse import ArgumentParser
from pathlib import Path



if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path("fine_tuning/results/comparison.json"))
    parser.add_argument("--base", type=float, required=True)
    parser.add_argument("--finetuned", type=float, required=True)
    parser.add_argument("--hosted", type=float, required=True)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps({"metric": "accuracy", "base": args.base, "fine_tuned": args.finetuned, "hosted": args.hosted}, indent=2) + "\n", encoding="utf-8")
