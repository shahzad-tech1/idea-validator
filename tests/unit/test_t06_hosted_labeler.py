import json
from pathlib import Path

import pytest

from fine_tuning import hosted_labeler as labeler
from fine_tuning import train
from fine_tuning.dataset import jsonl
from services.shared.schemas import DIMENSION_NAMES

DATA = Path("fine_tuning/data/t06-scorer-300-evidence")


@pytest.fixture
def setup_run(tmp_path, monkeypatch):
    source = tmp_path / "source"
    source.mkdir()
    for name in ("train", "validation", "test"):
        rows = [json.loads(line) for line in (DATA / f"{name}.jsonl").read_bytes().splitlines()]
        rows = ([next(r for r in rows if r["origin"] == "curated")]
                + [r for r in rows if r["origin"] == "m9_rule_teacher"][:2]
                if name == "train" else rows[:2])
        (source / f"{name}.jsonl").write_bytes(jsonl(rows))
    rubric = tmp_path / "rubric.md"
    rubric.write_text("rubric", encoding="utf-8")
    approval = tmp_path / "approval.json"
    approval.write_text("{}", encoding="utf-8")
    monkeypatch.setattr(labeler, "validate_rubric_approval", lambda *args: {"approved": True})
    return dict(data_dir=source, output_dir=tmp_path / "output", run_dir=tmp_path / "run",
                rubric=rubric, approval=approval, model="family", version="family-2026-01",
                split="train", batch_size=1, token_budget=1000000, max_output_tokens=1000,
                endpoint="https://provider.invalid/v1/chat/completions", live=True)


def response(payload, endpoint):
    del endpoint
    request = json.loads(payload["messages"][1]["content"])
    evidence = request["evidence"]
    scores = [{"dimension": dimension, "score": 1 if evidence else 0,
               "confidence": 0.4 if evidence else 0,
               "evidence_ids": [evidence[0]["evidence_id"]] if evidence else [],
               "features": {f"check_{i}": ("supported" if i == 1 else "contradicted") if evidence else "unknown" for i in range(1, 6)},
               "reason": "Evidence-based draft", "rubric_version": "rubric-v1"}
              for dimension in DIMENSION_NAMES]
    return json.dumps({"model": payload["model"], "choices": [{"finish_reason": "stop",
                       "message": {"content": json.dumps({"scores": scores})}}]}).encode()


def test_dry_run_and_budget_never_call_provider(setup_run):
    args = setup_run
    args["live"] = False
    result = labeler.run(**args, provider=lambda *_: pytest.fail("network call"))
    assert result["requests"] == 2 and result["estimated_token_reservation"] > 0
    assert not args["run_dir"].exists()
    args.update(live=True, token_budget=1)
    result = labeler.run(**args, provider=lambda *_: pytest.fail("network call"))
    assert not result["complete"] and result["sent"] == 0


def test_locked_journal_and_invalid_splits_make_no_request(setup_run):
    args = setup_run
    args["run_dir"].mkdir()
    (args["run_dir"] / ".labeling.lock").write_text("other process", encoding="utf-8")
    with pytest.raises(RuntimeError, match="journal is locked"):
        labeler.run(**args, provider=lambda *_: pytest.fail("network call"))
    (args["run_dir"] / ".labeling.lock").unlink()
    (args["data_dir"] / "test.jsonl").write_bytes((args["data_dir"] / "train.jsonl").read_bytes())
    with pytest.raises(ValueError, match="duplicate"):
        labeler.run(**args, provider=lambda *_: pytest.fail("network call"))


def test_resume_and_materialize_preserves_splits_and_provenance(setup_run):
    args = setup_run
    calls = []
    def provider(payload, endpoint):
        calls.append(payload)
        return response(payload, endpoint)
    assert not labeler.run(**args, provider=provider)["complete"]
    assert labeler.run(**args, provider=provider)["complete"]
    assert len(calls) == 2
    for name in ("validation", "test"):
        assert (args["data_dir"] / f"{name}.jsonl").read_bytes() == (args["output_dir"] / f"{name}.jsonl").read_bytes()
    original = [json.loads(x) for x in (args["data_dir"] / "train.jsonl").read_bytes().splitlines()]
    rows = [json.loads(x) for x in (args["output_dir"] / "train.jsonl").read_bytes().splitlines()]
    assert rows[0] == original[0]
    for index, (old, row) in enumerate(zip(original[1:], rows[1:])):
        assert row["id"] == old["id"] and row["messages"][:2] == old["messages"][:2]
        assert row["origin"] == "hosted_draft" and row["hand_checked"] is False
        assert row["content_sha256"] == labeler.digest(labeler.canonical(row["messages"]).encode())
        raw = (args["run_dir"] / f"{index:06}.response.json").read_bytes()
        assert row["provenance"]["raw_response_sha256"] == labeler.digest(raw)
        assert row["provenance"]["model_version"] == args["version"]
    with pytest.raises(FileExistsError):
        labeler.run(**args, provider=provider)


def test_training_verifies_recorded_hosted_response(setup_run):
    args = setup_run
    args["batch_size"] = 2
    labeler.run(**args, provider=response)
    rows = [json.loads(x) for x in (args["output_dir"] / "train.jsonl").read_bytes().splitlines()]
    row = next(r for r in rows if r["origin"] == "hosted_draft")
    rubric_hash = labeler.digest(args["rubric"].read_bytes())
    train.validate_hosted_provenance([row], rubric_hash)
    row["messages"][-1]["content"] = '{"scores": []}'
    with pytest.raises(ValueError, match="differs from the recorded response"):
        train.validate_hosted_provenance([row], rubric_hash)
    row["hand_checked"] = True  # Human corrections are separately bound by the review gate.
    train.validate_hosted_provenance([row], rubric_hash)
    with pytest.raises(ValueError, match="approved rubric"):
        train.validate_hosted_provenance([row], "other")


def test_test_split_stays_held_out(setup_run):
    args = setup_run
    args.update(split="test", batch_size=2)
    assert labeler.run(**args, provider=response)["complete"]
    for name in ("train", "validation"):
        assert (args["data_dir"] / f"{name}.jsonl").read_bytes() == (args["output_dir"] / f"{name}.jsonl").read_bytes()
    rows = [json.loads(x) for x in (args["output_dir"] / "test.jsonl").read_bytes().splitlines()]
    assert all(row["origin"] == "hosted_draft" for row in rows)


def test_chained_split_runs_keep_each_raw_response_link(setup_run):
    args = setup_run
    args["batch_size"] = 2
    assert labeler.run(**args, provider=response)["complete"]
    train_journal = args["run_dir"]
    args.update(data_dir=args["output_dir"], output_dir=args["output_dir"].parent / "chained",
                run_dir=args["run_dir"].parent / "test-run", split="test")
    assert labeler.run(**args, provider=response)["complete"]
    for split, journal in (("train", train_journal), ("test", args["run_dir"])):
        rows = [json.loads(x) for x in (args["output_dir"] / f"{split}.jsonl").read_bytes().splitlines()]
        for row in (r for r in rows if r["origin"] == "hosted_draft"):
            provenance = row["provenance"]
            assert Path(provenance["raw_response_directory"]) == journal
            raw = (journal / provenance["raw_response_file"]).read_bytes()
            assert labeler.digest(raw) == provenance["raw_response_sha256"]


def test_uncertain_request_never_retried(setup_run):
    args = setup_run
    def failure(*_):
        raise TimeoutError("unknown outcome")
    with pytest.raises(TimeoutError):
        labeler.run(**args, provider=failure)
    with pytest.raises(RuntimeError, match="manually reconcile"):
        labeler.run(**args, provider=lambda *_: pytest.fail("duplicate request"))
    assert not args["output_dir"].exists()


@pytest.mark.parametrize("bad", ["citation", "zero_citation", "zero_score", "nan", "model"])
def test_invalid_raw_response_is_preserved_and_not_retried(setup_run, bad):
    args = setup_run
    def provider(payload, endpoint):
        result = json.loads(response(payload, endpoint))
        answer = json.loads(result["choices"][0]["message"]["content"])
        score = answer["scores"][0]
        if bad == "citation":
            score.update(evidence_ids=["fabricated"], confidence=1)
        elif bad == "zero_citation":
            score.update(evidence_ids=["fabricated"], confidence=0, score=0)
        elif bad == "zero_score":
            score.update(evidence_ids=[], confidence=0, score=1)
        elif bad == "nan":
            score["score"] = float("nan")
        else:
            result["model"] = "wrong"
        result["choices"][0]["message"]["content"] = json.dumps(answer)
        return json.dumps(result).encode()
    with pytest.raises(ValueError):
        labeler.run(**args, provider=provider)
    assert (args["run_dir"] / "000000.response.json").exists()
    with pytest.raises(ValueError):
        labeler.run(**args, provider=lambda *_: pytest.fail("duplicate request"))


def test_live_requires_approval(setup_run):
    setup_run["approval"] = None
    with pytest.raises(ValueError, match="requires rubric approval"):
        labeler.run(**setup_run, provider=lambda *_: pytest.fail("network call"))
    assert not setup_run["run_dir"].exists()


def test_real_approval_gate_rejects_unapproved_rubric(setup_run, monkeypatch):
    from fine_tuning.train import validate_rubric_approval

    monkeypatch.setattr(labeler, "validate_rubric_approval", validate_rubric_approval)
    setup_run["rubric"] = Path("rubrics/rubric-v1-proposed.md")
    with pytest.raises(ValueError):
        labeler.run(**setup_run, provider=lambda *_: pytest.fail("network call"))
    assert not setup_run["run_dir"].exists()


def test_pilot_selection_and_together_resume_preserve_membership(tmp_path, monkeypatch):
    rubric = tmp_path / "rubric.md"
    rubric.write_text("rubric", encoding="utf-8")
    monkeypatch.setattr(labeler, "validate_rubric_approval", lambda *args: {"approved": True})
    args = dict(data_dir=DATA, output_dir=tmp_path / "output", run_dir=tmp_path / "run",
                rubric=rubric, approval=tmp_path / "approval", model="Qwen/Qwen3.5-9B",
                version="Qwen/Qwen3.5-9B", split="train", batch_size=4,
                token_budget=10000000, max_output_tokens=1000, endpoint="https://example.invalid",
                provider_name="together", pilot=True, live=False)
    first = labeler.run(**args)
    assert first == labeler.run(**args)
    assert first["requests"] == 10 and len(first["source_counts"]) == 3
    calls = []
    def provider(payload, endpoint):
        calls.append(payload)
        assert payload["reasoning"] == {"enabled": False}
        assert payload["response_format"]["type"] == "json_schema"
        assert "temperature" not in payload
        raw = json.loads(response(payload, endpoint))
        raw["model"] = "provider-returned-alias"
        return json.dumps(raw).encode()
    args["live"] = True
    assert not labeler.run(**args, provider=provider)["complete"]
    with pytest.raises(ValueError, match="binding mismatch"):
        labeler.run(**{**args, "pilot": False}, provider=lambda *_: pytest.fail("duplicate"))
    assert not labeler.run(**args, provider=provider)["complete"]
    assert labeler.run(**args, provider=provider)["complete"]
    assert len(calls) == 10
    for name in ("train", "validation", "test"):
        old = [json.loads(x) for x in (DATA / f"{name}.jsonl").read_bytes().splitlines()]
        new = [json.loads(x) for x in (args["output_dir"] / f"{name}.jsonl").read_bytes().splitlines()]
        assert [r["id"] for r in old] == [r["id"] for r in new]
        for before, after in zip(old, new):
            if before["id"] not in first["selection"]["ids"] or name != "train":
                assert before == after
    rows = [json.loads(x) for x in (args["output_dir"] / "train.jsonl").read_bytes().splitlines()]
    hosted = [r for r in rows if r["origin"] == "hosted_draft"]
    assert len(hosted) == 10
    train.validate_hosted_provenance(hosted, labeler.digest(rubric.read_bytes()))


def test_openai_payload_uses_completion_tokens(setup_run):
    def provider(payload, endpoint):
        assert payload["max_completion_tokens"] == 1000
        assert payload["reasoning_effort"] == "none"
        assert "temperature" not in payload and "max_tokens" not in payload
        return response(payload, endpoint)
    labeler.run(**setup_run, provider=provider)


def test_cli_uses_documented_together_endpoint(monkeypatch, capsys):
    import sys

    monkeypatch.setattr(labeler, "run", lambda **kwargs: {"endpoint": kwargs["endpoint"]})
    monkeypatch.setattr(sys, "argv", ["hosted_labeler", "--data-dir", "data", "--output-dir", "out",
                        "--run-dir", "run", "--rubric", "rubric", "--model", "qwen",
                        "--model-version", "qwen", "--split", "train", "--batch-size", "1",
                        "--token-budget", "1000", "--provider", "together"])
    labeler.main()
    assert json.loads(capsys.readouterr().out)["endpoint"] == "https://api.together.ai/v1/chat/completions"
