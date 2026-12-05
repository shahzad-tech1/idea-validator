"""Offline checks of archived bytes, source attribution and split isolation."""

import json
import shutil
from pathlib import Path

import pytest

from fine_tuning.evidence_pilot_public import build_verified as audit
from fine_tuning.groq_dimension_labeler import prepare_enriched_source


def test_verified_requests_and_source_receipts():
    result = audit.build()
    assert result["requests"] == 3
    assert result["evidence_items"] == 11
    assert result["canonical_heldout_overlap"] is False


def test_changed_archived_bytes_are_rejected(tmp_path, monkeypatch):
    shutil.copytree(audit.P, tmp_path / "pilot")
    pilot = tmp_path / "pilot"
    monkeypatch.setattr(audit, "P", pilot)
    monkeypatch.setattr(audit, "ARCHIVE", pilot / "archive")
    receipt = next(
        x
        for x in json.loads(
            (pilot / "archive/receipts.json").read_text(encoding="utf-8")
        )
        if x.get("status") == 200
    )
    (pilot / "archive/bodies" / (receipt["sha256"] + ".body")).write_bytes(b"tampered")
    with pytest.raises(ValueError, match="archived body mismatch"):
        audit.build()


def test_comment_attribution_requires_the_correct_item():
    receipts, _ = audit.inputs()
    receipt = next(x for x in receipts if "hn.algolia.com/api/v1/items/" in x["url"])
    body = audit.source_body(receipt)
    assert "auth headers" in audit.hn_item(body, 38012423)["text"]
    assert "3 days looking for" in audit.hn_item(body, 38050069)["text"]
    assert "3 days looking for" not in audit.hn_item(body, 38012423)["text"]
    with pytest.raises(ValueError, match="item missing"):
        audit.hn_item(body, -1)


def test_combined_prepared_split_preserves_other_rows_and_holdouts(tmp_path):
    audit.build()  # Reject changed requests or archives before preparing the split.
    source = Path("fine_tuning/data/t06-scorer-300-evidence")
    original = {
        r["id"]: r
        for r in map(json.loads, (source / "train.jsonl").read_bytes().splitlines())
    }
    examples = [
        ("openapi", "a93404eb4d8c1b2c265d22dd"),
        ("heatmap", "e6ab602318dcb5e7ecac69b1"),
        ("audiokit", "0cae95b65afb6a41bcbc97da"),
    ]
    current = source
    for name, example_id in examples:
        output = tmp_path / name
        prepare_enriched_source(
            source_dir=current,
            example_id=example_id,
            request_path=audit.P / f"{name}.request.json",
            output_dir=output,
            allow_evidence_corrections=True,
        )
        current = output
    prepared = {
        r["id"]: r
        for r in map(json.loads, (current / "train.jsonl").read_bytes().splitlines())
    }
    selected = {example_id for _, example_id in examples}
    assert set(prepared) == set(original)
    for name, example_id in examples:
        assert prepared[example_id]["messages"][1]["content"] == (
            audit.P / f"{name}.request.json"
        ).read_text(encoding="utf-8")
    assert all(prepared[key] == original[key] for key in original.keys() - selected)
    for split in ("validation", "test"):
        assert (current / f"{split}.jsonl").read_bytes() == (
            source / f"{split}.jsonl"
        ).read_bytes()
