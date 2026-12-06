"""Offline integrity and preservation checks for the v4 context corrections."""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from fine_tuning.dataset import canonical, validate_splits
from fine_tuning.evidence_public_scale.collect import canonical as url_key
from fine_tuning.evidence_public_scale.collect import rows, split_data
from fine_tuning.evidence_public_scale.yc_alternative.build import HERE, sha
from fine_tuning.evidence_public_scale.yc_alternative.context_v4 import (
    DEST,
    EXCLUDED,
    LEDGER,
    PICKS,
    PREVIOUS,
    SOURCE,
)
from services.shared.schemas import ScoreRequest
from services.workflow_providers import score_evidence

_, frozen, heldout = split_data()
manifest = json.loads((DEST / "manifest.json").read_text(encoding="utf-8"))
receipt = json.loads((HERE / "receipts.json").read_text(encoding="utf-8"))[-1]
raw = (HERE / "bodies" / (receipt["sha256"] + ".body")).read_bytes()
assert (
    receipt["status"] == 200
    and len(raw) == receipt["bytes"]
    and sha(raw) == receipt["sha256"] == manifest["archive_sha256"]
)
assert url_key(receipt["url"]) not in heldout
companies = {c["id"]: c for c in json.loads(raw)}
assert sha(LEDGER.read_bytes()) == manifest["context_assessment_sha256"]
assert (
    sha((HERE / "assessment-v3.jsonl").read_bytes())
    == manifest["prior_assessment_sha256"]
)
decisions = rows(LEDGER)
assert len(decisions) == 5 and {x["train_example_id"] for x in decisions} == set(
    PICKS
) | set(EXCLUDED)
assert manifest["context_corrected"] == len(PICKS) and manifest[
    "excluded_and_restored"
] == len(EXCLUDED)
datasets = {}
for directory, key in (
    (SOURCE, "source_split_sha256"),
    (PREVIOUS, "restoration_source_split_sha256"),
    (DEST, "split_sha256"),
):
    datasets[directory] = {}
    for name in ("train", "validation", "test"):
        data = (directory / (name + ".jsonl")).read_bytes()
        assert sha(data) == manifest[key][name]
        if name != "train":
            assert sha(data) == frozen[name]
        datasets[directory][name] = rows(directory / (name + ".jsonl"))
for name in ("validation", "test"):
    assert (
        (DEST / (name + ".jsonl")).read_bytes()
        == (SOURCE / (name + ".jsonl")).read_bytes()
        == (PREVIOUS / (name + ".jsonl")).read_bytes()
    )
left = (SOURCE / "train.jsonl").read_bytes().splitlines(keepends=True)
right = (DEST / "train.jsonl").read_bytes().splitlines(keepends=True)
assert len(left) == len(right)
old = {}
new = {}
for a, b in zip(left, right):
    x, y = json.loads(a), json.loads(b)
    assert x["id"] == y["id"]
    old[x["id"]] = x
    new[y["id"]] = y
    if x["id"] not in PICKS and x["id"] not in EXCLUDED:
        assert a == b
previous = {r["id"]: r for r in datasets[PREVIOUS]["train"]}
prior = {r["train_example_id"]: r for r in rows(HERE / "assessment-v3.jsonl")}
for d in decisions:
    k = d["train_example_id"]
    company = companies[d["directory_record_id"]]
    assert company["url"] == d["company_url"] and url_key(company["url"]) not in heldout
    assert old[k]["content_sha256"] == d["prior_content_sha256"]
    old_evidence = json.loads(old[k]["messages"][1]["content"])["evidence"][0]
    assert (
        old_evidence["evidence_id"]
        == d["prior_evidence_id"]
        == prior[k]["corrected_evidence_id"]
    )
    if k in EXCLUDED:
        assert d["reason"] == EXCLUDED[k] and d["disposition"] == "excluded_restored_v2"
        assert (
            new[k] == previous[k]
            and new[k]["content_sha256"]
            == d["restored_content_sha256"]
            == prior[k]["original_content_sha256"]
        )
        continue
    field, quote = PICKS[k]
    assert (
        d["disposition"] == "corrected"
        and (d["field"], d["quote"]) == (field, quote)
        and quote in company[field]
    )
    binding = {
        "archive_sha256": receipt["sha256"],
        "company_id": company["id"],
        "field": field,
        "quote": quote,
    }
    ident = "yc-directory-" + sha(canonical(binding).encode("utf-8"))
    payload = json.loads(new[k]["messages"][1]["content"])
    ev = payload["evidence"][0]
    assert (
        ev["evidence_id"]
        == d["corrected_evidence_id"]
        == ident
        != old_evidence["evidence_id"]
    )
    assert (
        ev["quote"] == quote
        and ev["url"] == receipt["url"]
        and d["archive_sha256"] == receipt["sha256"]
    )
    old_payload = json.loads(old[k]["messages"][1]["content"])
    assert (
        payload["idea"] == old_payload["idea"]
        and payload["rubric"] == old_payload["rubric"]
    )
    assert json.loads(new[k]["messages"][2]["content"]) == score_evidence(
        ScoreRequest.model_validate(payload)
    ).model_dump(mode="json")
validate_splits(datasets[DEST])
print(
    json.dumps(
        {
            "corrected": len(PICKS),
            "excluded_restored": len(EXCLUDED),
            "unchanged_train_rows_byte_identical": len(old) - 5,
            "heldout_byte_identical": True,
            "archive_and_source_hashes_verified": True,
        }
    )
)
