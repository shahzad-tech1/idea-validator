import json
from pathlib import Path

import pytest

from fine_tuning import pilot_report
from fine_tuning.dataset import canonical, jsonl
from fine_tuning.hosted_labeler import digest
from services.shared.schemas import DIMENSION_NAMES


@pytest.fixture
def journal(tmp_path):
    data = tmp_path / "data"
    run = tmp_path / "run"
    data.mkdir()
    run.mkdir()
    original = Path("fine_tuning/data/t06-scorer-300-evidence")
    for split in ("train", "validation", "test"):
        rows = [
            json.loads(line)
            for line in (original / f"{split}.jsonl").read_bytes().splitlines()
        ]
        (data / f"{split}.jsonl").write_bytes(jsonl(rows[:8]))
    hashes = {
        split: digest((data / f"{split}.jsonl").read_bytes())
        for split in ("train", "validation", "test")
    }
    binding = {
        "split": "train",
        "source_split_sha256": hashes,
        "source_dataset_sha256": digest(canonical(hashes).encode()),
        "model_version": "model-v1",
    }
    (run / "binding.json").write_text(json.dumps(binding), encoding="utf-8")
    rows = [
        json.loads(line) for line in (data / "train.jsonl").read_bytes().splitlines()
    ]
    targets = [r for r in rows if r["origin"] == "m9_rule_teacher"]
    assert len(targets) >= 2
    return data, run, targets


def reserve(run, row, index):
    payload = {
        "model": "model-v1",
        "messages": [{"role": "system", "content": "rubric"}, row["messages"][1]],
    }
    (run / f"{index:06}.request.json").write_text(
        json.dumps({"payload": payload, "token_reservation": 100}), encoding="utf-8"
    )


def answer(row):
    request = json.loads(row["messages"][1]["content"])
    evidence = request["evidence"]
    scores = [
        {
            "dimension": d,
            "score": 2 if evidence else 0,
            "confidence": 0.4 if evidence else 0,
            "evidence_ids": [evidence[0]["evidence_id"]] if evidence else [],
            "features": {
                f"check_{i}": ("supported" if i <= 2 else "contradicted")
                if evidence
                else "unknown"
                for i in range(1, 6)
            },
            "reason": "Proposed reason",
            "rubric_version": "rubric-v1",
        }
        for d in DIMENSION_NAMES
    ]
    return {
        "model": "model-v1",
        "choices": [
            {
                "finish_reason": "stop",
                "message": {"content": json.dumps({"scores": scores})},
            }
        ],
    }


def write_response(run, index, value):
    (run / f"{index:06}.response.json").write_text(json.dumps(value), encoding="utf-8")


def test_partial_journal_recorded_usage_and_invalid_grounding(journal):
    data, run, targets = journal
    reserve(run, targets[0], 0)
    raw = answer(targets[0])
    raw["usage"] = {
        "prompt_tokens": 12,
        "completion_tokens": 4,
        "total_tokens": 16,
        "cost": 0.01,
        "currency": "USD",
    }
    proposed = json.loads(raw["choices"][0]["message"]["content"])
    proposed["scores"][0].update(evidence_ids=["invented"], confidence=0.5)
    raw["choices"][0]["message"]["content"] = json.dumps(proposed)
    write_response(run, 0, raw)
    reserve(run, targets[1], 1)
    result = pilot_report.inspect(data, run)
    assert result["counts"] == {
        "responses": 1,
        "uncertain": 1,
        "not_requested": len(targets) - 2,
    }
    assert result["validity"]["answer_json_valid"]["valid"] == 1
    assert result["validity"]["labeler_valid"]["invalid"] == 1
    assert result["items"][0]["grounding"]["unknown_evidence_ids"] == ["invented"]
    assert result["usage"]["total_tokens"] == {"recorded_responses": 1, "sum": 16}
    assert result["recorded_costs"] == [{"index": 0, "amount": 0.01, "currency": "USD"}]
    assert result["confidence"]["count"] == 6


def test_invalid_json_missing_usage_and_abstention(journal):
    data, run, targets = journal
    reserve(run, targets[0], 0)
    raw = answer(targets[0])
    proposed = json.loads(raw["choices"][0]["message"]["content"])
    for score in proposed["scores"]:
        score.update(score=0, confidence=0, evidence_ids=[])
    raw["choices"][0]["message"]["content"] = json.dumps(proposed)
    write_response(run, 0, raw)
    reserve(run, targets[1], 1)
    (run / "000001.response.json").write_text("{bad", encoding="utf-8")
    result = pilot_report.inspect(data, run)
    assert result["validity"]["envelope_json_valid"] == {
        "valid": 1,
        "invalid": 1,
        "not_checked": 0,
    }
    assert result["validity"]["labeler_valid"]["valid"] == 1
    assert sum(d.get("abstentions", 0) for d in result["dimensions"].values()) == 6
    assert result["usage"]["total_tokens"] == {"recorded_responses": 0, "sum": None}
    assert result["recorded_costs"] == []


def test_invalid_original_schema_is_not_reported_as_valid_after_conversion(
    journal, monkeypatch
):
    data, run, targets = journal
    reserve(run, targets[0], 0)
    original = answer(targets[0])
    converted = original["choices"][0]["message"]["content"]
    original["choices"][0]["message"]["content"] = json.dumps({"draft": "compact"})
    write_response(run, 0, original)
    monkeypatch.setattr(
        pilot_report, "validate_answer", lambda *args, **kwargs: converted
    )
    item = pilot_report.inspect(data, run)["items"][0]
    assert item["schema_valid"] is False
    assert item["labeler_valid"] is True


def test_invalid_schema_and_conversion_record_both_failures(journal):
    data, run, targets = journal
    reserve(run, targets[0], 0)
    raw = answer(targets[0])
    raw["choices"][0]["message"]["content"] = json.dumps({"invalid": True})
    write_response(run, 0, raw)
    item = pilot_report.inspect(data, run)["items"][0]
    assert item["schema_valid"] is False
    assert item["labeler_valid"] is False


def test_rejects_mismatched_source_and_orphan(journal):
    data, run, targets = journal
    write_response(run, 0, answer(targets[0]))
    with pytest.raises(ValueError, match="orphan"):
        pilot_report.inspect(data, run)
    (data / "test.jsonl").write_text("", encoding="utf-8")
    with pytest.raises(ValueError, match="does not match"):
        pilot_report.inspect(data, run)
