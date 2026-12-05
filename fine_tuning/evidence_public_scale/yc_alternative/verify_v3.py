"""Verify v3 provenance, evidence identity, preserved rows, and split isolation."""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from fine_tuning.dataset import canonical, validate_splits
from fine_tuning.evidence_public_scale.collect import canonical as url_key
from fine_tuning.evidence_public_scale.collect import rows, split_data
from fine_tuning.evidence_public_scale.yc_alternative.build import HERE, sha
from fine_tuning.evidence_public_scale.yc_alternative.build import SELECT as PREVIOUS
from fine_tuning.evidence_public_scale.yc_alternative.expand_v3 import (
    DEST,
    EXCLUDED,
    LEDGER,
    PICKS,
    SOURCE,
)
from services.shared.schemas import ScoreRequest
from services.workflow_providers import score_evidence

_, frozen, heldout = split_data()
receipt = json.loads((HERE / "receipts.json").read_text(encoding="utf-8"))[-1]
raw = (HERE / "bodies" / (receipt["sha256"] + ".body")).read_bytes()
assert (
    receipt["status"] == 200
    and sha(raw) == receipt["sha256"]
    and len(raw) == receipt["bytes"]
)
assert url_key(receipt["url"]) not in heldout
companies = {x["id"]: x for x in json.loads(raw)}
manifest = json.loads((DEST / "manifest.json").read_text(encoding="utf-8"))
source_manifest = json.loads((SOURCE / "manifest.json").read_text(encoding="utf-8"))
assert manifest["archive_sha256"] == receipt["sha256"]
assert manifest["assessment_sha256"] == sha(LEDGER.read_bytes())
assert manifest["source_split_sha256"] == source_manifest["split_sha256"]
ledger = rows(LEDGER)
assert len(ledger) == 66 and {x["train_example_id"] for x in ledger} == set(
    PICKS
) | set(EXCLUDED)
assert manifest["selected"] == len(PICKS) and manifest["excluded"] == len(EXCLUDED)
splits = {n: rows(DEST / (n + ".jsonl")) for n in ("train", "validation", "test")}
for n in splits:
    assert (
        sha((SOURCE / (n + ".jsonl")).read_bytes())
        == manifest["source_split_sha256"][n]
    )
    assert sha((DEST / (n + ".jsonl")).read_bytes()) == manifest["split_sha256"][n]
    if n != "train":
        assert (SOURCE / (n + ".jsonl")).read_bytes() == (
            DEST / (n + ".jsonl")
        ).read_bytes() and manifest["split_sha256"][n] == frozen[n]
before_lines = (SOURCE / "train.jsonl").read_bytes().splitlines(keepends=True)
after_lines = (DEST / "train.jsonl").read_bytes().splitlines(keepends=True)
assert len(before_lines) == len(after_lines)
before = {}
after = {}
for left, right in zip(before_lines, after_lines):
    old, new = json.loads(left), json.loads(right)
    assert old["id"] == new["id"]
    before[old["id"]], after[new["id"]] = old, new
    if old["id"] not in PICKS:
        assert left == right
assert PREVIOUS.isdisjoint(PICKS)
for item in ledger:
    key = item["train_example_id"]
    old = before[key]
    new = after[key]
    company = companies[item["directory_record_id"]]
    assert (
        company["url"] == item["company_url"] and url_key(company["url"]) not in heldout
    )
    assert old["content_sha256"] == item["original_content_sha256"]
    if item["disposition"] == "excluded":
        assert key in EXCLUDED and item["reason"] == EXCLUDED[key] and old == new
        continue
    assert (
        item["disposition"] == "selected"
        and (item["field"], item["quote"]) == PICKS[key]
    )
    assert (
        item["quote"] in company[item["field"]]
        and item["archive_sha256"] == receipt["sha256"]
    )
    previous_evidence = json.loads(old["messages"][1]["content"])["evidence"][0]
    payload = json.loads(new["messages"][1]["content"])
    evidence = payload["evidence"][0]
    binding = {
        "archive_sha256": receipt["sha256"],
        "company_id": company["id"],
        "field": item["field"],
        "quote": item["quote"],
    }
    expected = "yc-directory-" + sha(canonical(binding).encode("utf-8"))
    assert item["original_evidence_id"] == previous_evidence["evidence_id"]
    assert (
        item["corrected_evidence_id"]
        == expected
        == evidence["evidence_id"]
        != previous_evidence["evidence_id"]
    )
    assert evidence["quote"] == item["quote"] and evidence["url"] == receipt["url"]
    original_payload = json.loads(old["messages"][1]["content"])
    assert (
        payload["idea"] == original_payload["idea"]
        and payload["rubric"] == original_payload["rubric"]
    )
    assert json.loads(new["messages"][2]["content"]) == score_evidence(
        ScoreRequest.model_validate(payload)
    ).model_dump(mode="json")
validate_splits(splits)
print(
    json.dumps(
        {
            "reviewed": len(ledger),
            "selected": len(PICKS),
            "excluded": len(EXCLUDED),
            "unchanged_train_rows_byte_identical": len(before) - len(PICKS),
            "prior_yc_corrections_preserved": len(PREVIOUS),
            "heldout_files_byte_identical": True,
            "archive_verified": True,
        }
    )
)
