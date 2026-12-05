"""Check the isolated evidence pilot against the existing frozen splits."""

import hashlib
import json
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[2]
PILOT = Path(__file__).resolve().parent
SPLITS = ROOT / "fine_tuning/data/t06-scorer-300-evidence"


def read_rows(path):
    return [
        json.loads(line)
        for line in path.read_text(encoding="utf-8-sig").splitlines()
        if line.strip()
    ]


def main():
    manifest = json.loads((SPLITS / "manifest.json").read_text(encoding="utf-8"))
    groups = {}
    for name in ("train", "validation", "test"):
        raw = (SPLITS / f"{name}.jsonl").read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        if digest != manifest["splits"][name]["sha256"]:
            raise ValueError(f"{name} split differs from recorded manifest")
        groups[name] = read_rows(SPLITS / f"{name}.jsonl")
    idsets = {name: {row["id"] for row in rows} for name, rows in groups.items()}
    if any(
        idsets[a] & idsets[b]
        for a, b in (("train", "test"), ("train", "validation"), ("test", "validation"))
    ):
        raise ValueError("split IDs overlap")
    heldout = json.dumps(groups["test"] + groups["validation"]).lower()
    seen = set()
    records = read_rows(PILOT / "evidence.jsonl")
    for record in records:
        if record["id"] in seen:
            raise ValueError("duplicate evidence id")
        seen.add(record["id"])
        if record["train_example_id"] not in idsets["train"]:
            raise ValueError("pilot target is not in train")
        if not record["observation"] or not record["scope"]:
            raise ValueError("missing observation or limitation")
        for key in ("source_url", "anchor_url"):
            url = record[key]
            if urlsplit(url).scheme != "https" or urlsplit(url).hostname not in {
                "github.com",
                "news.ycombinator.com",
                "www.ycombinator.com",
            }:
                raise ValueError("unexpected source URL")
            if url.lower() in heldout:
                raise ValueError(f"pilot URL found in held-out split: {url}")
    print(
        json.dumps(
            {
                "records": len(records),
                "train_examples": len({r["train_example_id"] for r in records}),
                "split_sha256": {
                    name: manifest["splits"][name]["sha256"] for name in groups
                },
                "exact_heldout_url_overlap": False,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
