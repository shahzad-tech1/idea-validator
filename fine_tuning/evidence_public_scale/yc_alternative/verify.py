"""Offline integrity check of archived YC fields and corrected dataset."""

import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from fine_tuning.dataset import canonical as serial
from fine_tuning.dataset import validate_splits
from fine_tuning.evidence_public_scale.collect import canonical, rows, split_data
from fine_tuning.evidence_public_scale.yc_alternative.build import (
    DEST,
    HERE,
    SELECT,
    SELECTION,
    SOURCE,
)


def sha(b):
    return hashlib.sha256(b).hexdigest()


_, hashes, heldout = split_data()
original = {n: rows(SOURCE / (n + ".jsonl")) for n in ("train", "validation", "test")}
manifest = json.loads((DEST / "manifest.json").read_text(encoding="utf-8"))
receipt = json.loads((HERE / "receipts.json").read_text(encoding="utf-8"))[-1]
raw = (HERE / "bodies" / (receipt["sha256"] + ".body")).read_bytes()
assert (
    receipt["status"] == 200
    and sha(raw) == receipt["sha256"] == manifest["archive_sha256"]
)
assert len(raw) == receipt["bytes"]
assert manifest["source_split_sha256"] == {
    n: sha((SOURCE / (n + ".jsonl")).read_bytes()) for n in original
}
selection = rows(SELECTION)
assert sha(SELECTION.read_bytes()) == manifest["selection_sha256"]
assert {r["train_example_id"] for r in selection} == SELECT and len(selection) == len(
    SELECT
)
companies = {c["id"]: c for c in json.loads(raw)}
generated = {n: rows(DEST / (n + ".jsonl")) for n in ("train", "validation", "test")}
train = {r["id"]: r for r in generated["train"]}
prior = {r["id"]: r for r in original["train"]}
for item in selection:
    company = companies[item["directory_record_id"]]
    assert (
        company["url"] == item["company_url"]
        and canonical(company["url"]) not in heldout
    )
    assert company[item["field"]].strip() == item["quote"]
    assert (
        prior[item["train_example_id"]]["content_sha256"]
        == item["original_content_sha256"]
    )
    evidence = json.loads(train[item["train_example_id"]]["messages"][1]["content"])[
        "evidence"
    ]
    old = json.loads(prior[item["train_example_id"]]["messages"][1]["content"])[
        "evidence"
    ][0]
    binding = {
        "archive_sha256": receipt["sha256"],
        "company_id": company["id"],
        "field": item["field"],
        "quote": item["quote"],
    }
    expected_id = "yc-directory-" + sha(serial(binding).encode("utf-8"))
    assert old["evidence_id"] == item["original_evidence_id"]
    assert item["corrected_evidence_id"] == expected_id != old["evidence_id"]
    assert (
        len(evidence) == 1
        and evidence[0]["evidence_id"] == expected_id
        and evidence[0]["quote"] == item["quote"]
        and evidence[0]["url"] == receipt["url"]
    )
assert all(train[k] == prior[k] for k in prior.keys() - SELECT)
source_lines = (SOURCE / "train.jsonl").read_bytes().splitlines(keepends=True)
dest_lines = (DEST / "train.jsonl").read_bytes().splitlines(keepends=True)
assert len(source_lines) == len(dest_lines) == len(prior) == len(train)
unchanged = 0
non_yc = 0
for before, after in zip(source_lines, dest_lines):
    row = json.loads(before)
    assert json.loads(after)["id"] == row["id"]
    if row["id"] not in SELECT:
        assert before == after
        unchanged += 1
    payload = json.loads(row["messages"][1]["content"])
    is_yc = any(e.get("source") == "yc" for e in payload.get("evidence", []))
    if not is_yc:
        assert before == after
        non_yc += 1
for name in generated:
    assert (
        sha((DEST / (name + ".jsonl")).read_bytes()) == manifest["split_sha256"][name]
    )
    if name != "train":
        assert manifest["split_sha256"][name] == hashes[name]
validate_splits(generated)
print(
    json.dumps(
        {
            "verified_selections": len(selection),
            "archive_bytes": len(raw),
            "unchanged_train_rows": unchanged,
            "non_yc_train_rows_byte_identical": non_yc,
            "heldout_hashes_unchanged": True,
        }
    )
)
