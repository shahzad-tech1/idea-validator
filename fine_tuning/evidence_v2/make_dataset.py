"""Write a NEW dataset copy whose training scorer rows use enriched evidence packs.

Validation and test are copied byte for byte. Any added evidence item that would
share a card or URL with validation/test is dropped, so the copy passes the
leakage check in `fine_tuning.dataset.validate_splits`. Training rows keep their
original rule-teacher answer; the hosted labeler later replaces it with a
proposed label that still needs human review.

    python -m fine_tuning.evidence_v2.make_dataset --packs fine_tuning/evidence_v2/pilot/packs.jsonl \
        --output-dir fine_tuning/data/m10-enriched-pilot --only-packed
"""

from __future__ import annotations

import argparse
import json
from datetime import UTC, datetime
from hashlib import sha256
from pathlib import Path

from fine_tuning.dataset import canonical, evidence_keys, metadata_urls, validate_splits
from fine_tuning.evidence_v2.build_packs import ROOT, SOURCE

SPLITS = ("train", "validation", "test")


def held_out_keys(splits: dict[str, list[dict]], urls: dict[str, str]) -> set[str]:
    from fine_tuning.dataset import leakage_keys

    return {
        key
        for name in ("validation", "test")
        for row in splits[name]
        for key in leakage_keys(row, urls)
    }


def item_keys(item: dict) -> set[str]:
    probe = {
        "id": item["card_id"],
        "messages": [{}, {"content": json.dumps({"evidence": [item]})}],
    }
    return evidence_keys(probe)


def enrich_row(row: dict, pack: dict, forbidden: set[str]) -> tuple[dict, int]:
    if pack["original_content_sha256"] != row["content_sha256"]:
        raise ValueError(f"pack for {row['id']} was built from different content")
    original = json.loads(row["messages"][1]["content"])["evidence"]
    original_ids = {item["evidence_id"] for item in original}
    kept, dropped = [], 0
    for item in pack["input"]["evidence"]:
        if item["evidence_id"] not in original_ids and item_keys(item) & forbidden:
            dropped += 1
            continue
        kept.append(item)
    messages = [
        dict(row["messages"][0]),
        {"role": "user", "content": canonical({**pack["input"], "evidence": kept})},
        dict(row["messages"][2]),
    ]
    new = {
        **row,
        "messages": messages,
        "hand_checked": False,
        "content_sha256": sha256(canonical(messages).encode()).hexdigest(),
    }
    return new, dropped


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--source", type=Path, default=SOURCE)
    parser.add_argument("--packs", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument(
        "--only-packed",
        action="store_true",
        help="drop training scorer rows without a pack (for a pilot)",
    )
    args = parser.parse_args()
    if args.output_dir.exists():
        raise SystemExit(f"{args.output_dir} exists; never overwrite datasets")
    raw = {name: (args.source / f"{name}.jsonl").read_bytes() for name in SPLITS}
    splits = {
        name: [json.loads(line) for line in data.splitlines() if line.strip()]
        for name, data in raw.items()
    }
    packs = {
        p["train_example_id"]: p
        for p in map(json.loads, args.packs.read_text(encoding="utf-8").splitlines())
    }
    forbidden = held_out_keys(splits, metadata_urls())
    train, dropped = [], 0
    for row in splits["train"]:
        if row.get("origin") != "m9_rule_teacher":
            train.append(row)
        elif row["id"] in packs:
            new, lost = enrich_row(row, packs[row["id"]], forbidden)
            train.append(new)
            dropped += lost
        elif not args.only_packed:
            train.append(row)
    missing = set(packs) - {row["id"] for row in train}
    if missing:
        raise ValueError(f"packs for unknown training rows: {sorted(missing)[:3]}")
    validate_splits(
        {"train": train, "validation": splits["validation"], "test": splits["test"]}
    )
    args.output_dir.mkdir(parents=True)
    train_bytes = "".join(canonical(row) + "\n" for row in train).encode("utf-8")
    (args.output_dir / "train.jsonl").write_bytes(train_bytes)
    for name in ("validation", "test"):
        (args.output_dir / f"{name}.jsonl").write_bytes(raw[name])
    manifest = {
        "derived_from": str(args.source.relative_to(ROOT)).replace("\\", "/"),
        "source_split_sha256": {
            name: sha256(data).hexdigest() for name, data in raw.items()
        },
        "packs_sha256": sha256(args.packs.read_bytes()).hexdigest(),
        "split_sha256": {
            "train": sha256(train_bytes).hexdigest(),
            **{name: sha256(raw[name]).hexdigest() for name in ("validation", "test")},
        },
        "enriched_rows": sum(row["id"] in packs for row in train),
        "train_rows": len(train),
        "dropped_for_leakage": dropped,
        "labels": "rule-teacher placeholders; no hosted or human labels yet",
        "created_at": datetime.now(UTC).isoformat(timespec="seconds"),
    }
    (args.output_dir / "manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8", newline="\n"
    )
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
