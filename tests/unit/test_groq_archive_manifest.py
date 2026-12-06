import json
from pathlib import Path

import pytest

from fine_tuning import groq_dimension_labeler as labeler

PILOT = Path("fine_tuning/evidence_pilot_public")

# Archive body files (.bin) are gitignored to prevent accidental model-weight commits.
# These tests require the full local pilot dataset; skip them in CI where only the
# manifests/JSONL fixtures are present but the fetched-body cache is absent.
pytestmark = pytest.mark.skipif(
    not any((PILOT / "archive" / "bodies").glob("*.bin")),
    reason="archive body files not available; run locally where full pilot data exists",
)


@pytest.mark.parametrize("request_name,manifest_name", [
    ("heatmap.request.json", "input_sources.jsonl"),
    ("bose-demand-v4-content-bound.request.json", "bose-demand-v4-content-bound.ledger.json"),
])
def test_existing_manifests_verify_and_bind(request_name, manifest_name):
    request = (PILOT / request_name).read_text(encoding="utf-8")
    proof = labeler._require_v2_archive_proof(request, PILOT / manifest_name)
    binding = {"check_evidence_v2": True, "validator": labeler._v2_validator_binding(), "archive_proof": proof}
    labeler._check_v2_binding(binding, request)
    binding["archive_proof"]["manifest_sha256"] = "0" * 64
    with pytest.raises(ValueError, match="proof binding mismatch"):
        labeler._check_v2_binding(binding, request)


def test_manifest_rejects_changed_mapping_and_ambiguous_entries(tmp_path):
    request = (PILOT / "heatmap.request.json").read_text(encoding="utf-8")
    entries = [json.loads(line) for line in (PILOT / "input_sources.jsonl").read_text(encoding="utf-8").splitlines()]
    manifest = tmp_path / "sources.jsonl"
    entries.append(dict(entries[0]))
    manifest.write_text("\n".join(json.dumps(e) for e in entries), encoding="utf-8")
    with pytest.raises(ValueError, match="ambiguous"):
        labeler._require_v2_archive_proof(request, manifest)
    entries.pop()
    entries[0]["url"] = "https://example.com/changed"
    manifest.write_text("\n".join(json.dumps(e) for e in entries), encoding="utf-8")
    with pytest.raises(ValueError, match="mapping missing"):
        labeler._require_v2_archive_proof(request, manifest)


def test_manifest_detects_corrupted_body(monkeypatch):
    request = (PILOT / "heatmap.request.json").read_text(encoding="utf-8")
    original = Path.read_bytes
    def corrupt(path):
        data = original(path)
        return data + b"corrupt" if path.name.startswith("6e822672") else data
    monkeypatch.setattr(Path, "read_bytes", corrupt)
    with pytest.raises(ValueError, match="body hash mismatch"):
        labeler._require_v2_archive_proof(request, PILOT / "input_sources.jsonl")


def test_hn_quote_must_belong_to_the_cited_item(tmp_path):
    request = json.loads((PILOT / "bose-demand-v4-content-bound.request.json").read_text(encoding="utf-8"))
    ledger = json.loads((PILOT / "bose-demand-v4-content-bound.ledger.json").read_text(encoding="utf-8"))
    request["evidence"][1]["url"] = request["evidence"][0]["url"]
    ledger["items"][1]["url"] = request["evidence"][0]["url"]
    manifest = tmp_path / "ledger.json"
    manifest.write_text(json.dumps(ledger), encoding="utf-8")
    with pytest.raises(ValueError, match="quote absent from cited archive item"):
        labeler._require_v2_archive_proof(json.dumps(request), manifest)


@pytest.mark.parametrize("wrong_url", [
    "https://example.com/pretend-source",
    "https://github.com/other/heatmap.js",
    "https://github.com/pa7/heatmap.js/blob/master/other.html",
])
def test_manifest_rejects_misattributed_body(tmp_path, wrong_url):
    request = json.loads((PILOT / "heatmap.request.json").read_text(encoding="utf-8"))
    entries = [json.loads(line) for line in (PILOT / "input_sources.jsonl").read_text(encoding="utf-8").splitlines()]
    request["evidence"][0]["url"] = wrong_url
    entries[0]["url"] = wrong_url
    manifest = tmp_path / "sources.jsonl"
    manifest.write_text("\n".join(json.dumps(e) for e in entries), encoding="utf-8")
    with pytest.raises(ValueError, match="receipt source mismatch"):
        labeler._require_v2_archive_proof(json.dumps(request), manifest)


def test_direct_source_and_yc_aggregate_handling():
    assert labeler._same_archive_source("https://example.com/page", "https://example.com/page")
    aggregate = "https://yc-oss.github.io/api/companies/all.json"
    assert not labeler._same_archive_source(aggregate, aggregate)
    assert not labeler._same_archive_source("https://www.ycombinator.com/companies/wevorce", aggregate)


def test_yc_selection_manifest_verifies_dataset_and_rejects_wrong_record(tmp_path):
    yc = Path("fine_tuning/evidence_public_scale/yc_alternative")
    manifest = yc / "selection-v2.jsonl"
    entries = [json.loads(line) for line in manifest.read_text(encoding="utf-8").splitlines()]
    entry = entries[0]
    dataset = Path("fine_tuning/data/t06-public-yc-context-corrected-v2/train.jsonl")
    row = next(json.loads(line) for line in dataset.read_text(encoding="utf-8").splitlines()
               if json.loads(line)["id"] == entry["train_example_id"])
    request = row["messages"][1]["content"]
    proof = labeler._require_v2_archive_proof(request, manifest)
    assert entry["archive_sha256"] in proof["body_sha256"]
    entries[0]["directory_record_id"] = entries[1]["directory_record_id"]
    changed = tmp_path / "selection.jsonl"
    changed.write_text("\n".join(json.dumps(e) for e in entries), encoding="utf-8")
    with pytest.raises(ValueError, match="record ID or URL"):
        labeler._require_v2_archive_proof(request, changed)


def test_completed_bose_journal_replays_historical_validator(tmp_path):
    journal = PILOT / "bose-manifest-pilot-journal"
    request = (PILOT / "bose-demand-v4-content-bound.request.json").read_text(encoding="utf-8")
    binding = json.loads((journal / "binding.json").read_bytes())
    assert binding["validator"]["sha256"] != labeler._v2_validator_binding()["sha256"]
    labeler._check_v2_binding(binding, request)
    labeler.export_dataset(source_dir=PILOT / "source-bose-demand-v4-content-bound",
                           example_id="97f9d81e1e758a7a448b47d8",
                           rubric=Path("rubrics/rubric-v1-proposed.md"),
                           approval=Path("fine_tuning/rubric-approval.json"),
                           run_dir=journal, output_dir=tmp_path / "export")
    rows = [json.loads(line) for line in (tmp_path / "export" / "train.jsonl").read_text(encoding="utf-8").splitlines()]
    row = next(row for row in rows if row["id"] == "97f9d81e1e758a7a448b47d8")
    rubric = Path("rubrics/rubric-v1-proposed.md").read_text(encoding="utf-8")
    labeler.validate_dataset_provenance(row, labeler.digest(rubric.encode()), rubric, binding["rubric_approval"])


def test_historical_snapshot_tampering_fails(monkeypatch):
    binding = json.loads((PILOT / "bose-manifest-pilot-journal" / "binding.json").read_bytes())
    original = Path.read_bytes
    def corrupt(path):
        data = original(path)
        return data + b" " if path.name == "groq_dimension_labeler_fc881f666cdc7021.py" else data
    monkeypatch.setattr(Path, "read_bytes", corrupt)
    with pytest.raises(ValueError, match="historical v2 validator hash mismatch"):
        labeler._historical_validator(binding)
