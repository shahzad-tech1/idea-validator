"""Prepare a separate, unreviewed scorer source with the approved rubric offline."""

import argparse
import hashlib
import json
from pathlib import Path

from fine_tuning.dataset import canonical, jsonl, validate_splits
from fine_tuning.hosted_labeler import SYSTEM, exclusive, prompt_rubric
from fine_tuning.train import validate_rows, validate_rubric_approval


def prepare(source_dir: Path, output_dir: Path, rubric: Path, approval: Path) -> None:
    source, output = source_dir.resolve(), output_dir.resolve()
    if output.exists():
        raise FileExistsError("output directory already exists")
    for path in (source, rubric.resolve(), approval.resolve()):
        if output == path or output in path.parents or path in output.parents:
            raise ValueError("output must be separate from source, rubric and approval")
    binding = validate_rubric_approval(rubric, approval)
    rubric_bytes = rubric.read_bytes()
    if hashlib.sha256(rubric_bytes).hexdigest() != binding["rubric_sha256"]:
        raise ValueError("rubric changed during validation")
    raw = {
        name: (source / f"{name}.jsonl").read_bytes()
        for name in ("train", "validation", "test")
    }
    splits = {
        name: [json.loads(line) for line in data.splitlines() if line.strip()]
        for name, data in raw.items()
    }
    validate_splits(splits)
    validate_rows(splits)
    rows = [row for row in splits["train"] if row.get("origin") == "m9_rule_teacher"]
    if not rows or any(row.get("origin") == "hosted_draft" for row in splits["train"]):
        raise ValueError(
            "source must contain rule-teacher scorers and no hosted drafts"
        )
    system = SYSTEM + prompt_rubric(rubric_bytes.decode("utf-8"))
    for row in rows:
        row["messages"][0] = {"role": "system", "content": system}
        row["content_sha256"] = hashlib.sha256(
            canonical(row["messages"]).encode()
        ).hexdigest()
        row["hand_checked"] = False
        row.pop("review_decision", None)
        row.pop("provenance", None)
    validate_splits(splits)
    validate_rows(splits)
    if validate_rubric_approval(rubric, approval) != binding:
        raise ValueError("rubric approval changed during preparation")
    if any(
        (source / f"{name}.jsonl").read_bytes() != data for name, data in raw.items()
    ):
        raise ValueError("source changed during preparation")
    result = {
        name: jsonl(splits[name]) if name == "train" else data
        for name, data in raw.items()
    }
    output.mkdir(parents=True, exist_ok=False)
    for name, data in result.items():
        exclusive(output / f"{name}.jsonl", data)
    manifest = {
        "source_dataset": str(source),
        "rubric_approval": binding,
        "scorer_rows": len(rows),
        "source_split_sha256": {
            n: hashlib.sha256(data).hexdigest() for n, data in raw.items()
        },
        "split_sha256": {
            n: hashlib.sha256(data).hexdigest() for n, data in result.items()
        },
    }
    exclusive(
        output / "manifest.json", (json.dumps(manifest, indent=2) + "\n").encode()
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("source-dir", "output-dir", "rubric", "approval"):
        parser.add_argument("--" + name, type=Path, required=True)
    prepare(**vars(parser.parse_args()))
