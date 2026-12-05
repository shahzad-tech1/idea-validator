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
        rows = [
            json.loads(line)
            for line in (DATA / f"{name}.jsonl").read_bytes().splitlines()
        ]
        rows = (
            [next(r for r in rows if r["origin"] == "curated")]
            + [r for r in rows if r["origin"] == "m9_rule_teacher"][:2]
            if name == "train"
            else rows[:2]
        )
        (source / f"{name}.jsonl").write_bytes(jsonl(rows))
    rubric = tmp_path / "rubric.md"
    rubric.write_text("rubric", encoding="utf-8")
    approval = tmp_path / "approval.json"
    approval.write_text("{}", encoding="utf-8")
    monkeypatch.setattr(
        labeler, "validate_rubric_approval", lambda *args: {"approved": True}
    )
    return dict(
        data_dir=source,
        output_dir=tmp_path / "output",
        run_dir=tmp_path / "run",
        rubric=rubric,
        approval=approval,
        model="family",
        version="family-2026-01",
        split="train",
        batch_size=1,
        token_budget=1000000,
        max_output_tokens=800,
        endpoint="https://provider.invalid/v1/chat/completions",
        live=True,
    )


def response(payload, endpoint):
    del endpoint
    request = json.loads(payload["messages"][1]["content"])
    evidence = request["evidence"]
    scores = [
        {
            "dimension": dimension,
            "evidence_ids": [evidence[0]["evidence_id"]] if evidence else [],
            "features": {
                f"check_{i}": ("supported" if i == 1 else "contradicted")
                if evidence
                else "unknown"
                for i in range(1, 6)
            },
            "reason": "Evidence-based draft",
        }
        for dimension in DIMENSION_NAMES
    ]
    return json.dumps(
        {
            "model": payload["model"],
            "choices": [
                {
                    "finish_reason": "stop",
                    "message": {"content": json.dumps({"scores": scores})},
                }
            ],
        }
    ).encode()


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
    (args["data_dir"] / "test.jsonl").write_bytes(
        (args["data_dir"] / "train.jsonl").read_bytes()
    )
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
        assert (args["data_dir"] / f"{name}.jsonl").read_bytes() == (
            args["output_dir"] / f"{name}.jsonl"
        ).read_bytes()
    original = [
        json.loads(x)
        for x in (args["data_dir"] / "train.jsonl").read_bytes().splitlines()
    ]
    rows = [
        json.loads(x)
        for x in (args["output_dir"] / "train.jsonl").read_bytes().splitlines()
    ]
    assert rows[0] == original[0]
    for index, (old, row) in enumerate(zip(original[1:], rows[1:])):
        assert row["id"] == old["id"] and row["messages"][:2] == old["messages"][:2]
        assert row["origin"] == "hosted_draft" and row["hand_checked"] is False
        assert row["content_sha256"] == labeler.digest(
            labeler.canonical(row["messages"]).encode()
        )
        raw = (args["run_dir"] / f"{index:06}.response.json").read_bytes()
        assert row["provenance"]["raw_response_sha256"] == labeler.digest(raw)
        assert row["provenance"]["model_version"] == args["version"]
    with pytest.raises(FileExistsError):
        labeler.run(**args, provider=provider)


def test_training_verifies_recorded_hosted_response(setup_run):
    args = setup_run
    args["batch_size"] = 2
    labeler.run(**args, provider=response)
    rows = [
        json.loads(x)
        for x in (args["output_dir"] / "train.jsonl").read_bytes().splitlines()
    ]
    row = next(r for r in rows if r["origin"] == "hosted_draft")
    rubric_hash = labeler.digest(args["rubric"].read_bytes())
    train.validate_hosted_provenance([row], rubric_hash)
    row["messages"][-1]["content"] = '{"scores": []}'
    with pytest.raises(ValueError, match="differs from the recorded response"):
        train.validate_hosted_provenance([row], rubric_hash)
    row["hand_checked"] = (
        True  # Human corrections are separately bound by the review gate.
    )
    train.validate_hosted_provenance([row], rubric_hash)
    with pytest.raises(ValueError, match="approved rubric"):
        train.validate_hosted_provenance([row], "other")


def test_test_split_stays_held_out(setup_run):
    args = setup_run
    args.update(split="test", batch_size=2)
    assert labeler.run(**args, provider=response)["complete"]
    for name in ("train", "validation"):
        assert (args["data_dir"] / f"{name}.jsonl").read_bytes() == (
            args["output_dir"] / f"{name}.jsonl"
        ).read_bytes()
    rows = [
        json.loads(x)
        for x in (args["output_dir"] / "test.jsonl").read_bytes().splitlines()
    ]
    assert all(row["origin"] == "hosted_draft" for row in rows)


def test_chained_split_runs_keep_each_raw_response_link(setup_run):
    args = setup_run
    args["batch_size"] = 2
    assert labeler.run(**args, provider=response)["complete"]
    train_journal = args["run_dir"]
    args.update(
        data_dir=args["output_dir"],
        output_dir=args["output_dir"].parent / "chained",
        run_dir=args["run_dir"].parent / "test-run",
        split="test",
    )
    assert labeler.run(**args, provider=response)["complete"]
    for split, journal in (("train", train_journal), ("test", args["run_dir"])):
        rows = [
            json.loads(x)
            for x in (args["output_dir"] / f"{split}.jsonl").read_bytes().splitlines()
        ]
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


def test_offline_partial_recovery_preserves_invalid_and_unattempted(setup_run):
    args = setup_run
    labeler.run(**args, provider=response)

    def invalid(payload, endpoint):
        raw = json.loads(response(payload, endpoint))
        raw["choices"][0]["finish_reason"] = "length"
        return json.dumps(raw).encode()

    with pytest.raises(ValueError):
        labeler.run(**args, provider=invalid)
    before = {p.name: p.read_bytes() for p in args["run_dir"].glob("*.json")}
    result = labeler.run(
        **{**args, "live": False, "recover_partial": True},
        provider=lambda *_: pytest.fail("offline recovery called provider"),
    )
    assert result["sent"] == 0 and not result["complete"]
    assert len(result["invalid_response_ids"]) == 1
    assert before == {p.name: p.read_bytes() for p in args["run_dir"].glob("*.json")}
    original = [
        json.loads(x)
        for x in (args["data_dir"] / "train.jsonl").read_bytes().splitlines()
    ]
    recovered = [
        json.loads(x)
        for x in (args["output_dir"] / "train.jsonl").read_bytes().splitlines()
    ]
    assert recovered[1]["origin"] == "hosted_draft"
    assert recovered[2] == original[2]
    train.validate_hosted_provenance(
        [recovered[1]], labeler.digest(args["rubric"].read_bytes())
    )


def test_offline_partial_recovery_reports_uncertain(setup_run):
    args = setup_run
    with pytest.raises(TimeoutError):
        labeler.run(**args, provider=lambda *_: (_ for _ in ()).throw(TimeoutError()))
    result = labeler.run(
        **{**args, "live": False, "recover_partial": True},
        provider=lambda *_: pytest.fail("offline recovery called provider"),
    )
    assert len(result["uncertain_request_ids"]) == 1
    assert len(result["unattempted_ids"]) == 1
    assert result["sent"] == 0 and not result["complete"]
    with pytest.raises(RuntimeError, match="manually reconcile"):
        labeler.run(
            **{**args, "output_dir": args["output_dir"].parent / "other"},
            provider=lambda *_: pytest.fail("uncertain request retried"),
        )


def test_rate_limit_stops_without_automatic_retry(setup_run):
    from urllib.error import HTTPError

    args = {**setup_run, "provider_name": "groq", "confirm_free_tier": True}
    calls = []

    def rate_limited(*_):
        calls.append(1)
        raise HTTPError(
            "https://api.example.invalid",
            429,
            "rate limited",
            {"Retry-After": "90"},
            None,
        )

    with pytest.raises(HTTPError) as failure:
        labeler.run(**args, provider=rate_limited)
    assert failure.value.code == 429 and len(calls) == 1
    assert (args["run_dir"] / "000000.request.json").exists()
    assert (
        json.loads((args["run_dir"] / "errors/000000.json").read_text())["headers"][
            "retry-after"
        ]
        == "90"
    )
    assert not (args["run_dir"] / "000000.response.json").exists()
    with pytest.raises(RuntimeError, match="manually reconcile"):
        labeler.run(**args, provider=lambda *_: pytest.fail("must not resend"))


def test_pilot_can_keep_invalid_response_and_continue_without_repeating(
    tmp_path, monkeypatch
):
    rubric = tmp_path / "rubric.md"
    rubric.write_text("rubric", encoding="utf-8")
    monkeypatch.setattr(
        labeler, "validate_rubric_approval", lambda *args: {"approved": True}
    )
    args = dict(
        data_dir=DATA,
        output_dir=tmp_path / "output",
        run_dir=tmp_path / "run",
        rubric=rubric,
        approval=tmp_path / "approval",
        model="model",
        version="model",
        split="train",
        batch_size=1,
        token_budget=10000000,
        max_output_tokens=800,
        endpoint="https://example.invalid",
        pilot=True,
        live=True,
        continue_after_invalid=True,
    )
    calls = []

    def provider(payload, endpoint):
        calls.append(payload["messages"][1]["content"])
        raw = json.loads(response(payload, endpoint))
        if len(calls) == 1:
            answer = json.loads(raw["choices"][0]["message"]["content"])
            answer["scores"][0]["features"]["check_1"] = "invalid"
            raw["choices"][0]["message"]["content"] = json.dumps(answer)
        return json.dumps(raw).encode()

    assert labeler.run(**args, provider=provider)["sent"] == 1
    assert labeler.run(**args, provider=provider)["sent"] == 1
    assert len(calls) == 2 and calls[0] != calls[1]
    assert (args["run_dir"] / "000000.response.json").exists()
    assert (args["run_dir"] / "000001.response.json").exists()


@pytest.mark.parametrize(
    "bad", ["citation", "missing_citation", "status", "truncated", "model"]
)
def test_invalid_raw_response_is_preserved_and_not_retried(setup_run, bad):
    args = setup_run

    def provider(payload, endpoint):
        result = json.loads(response(payload, endpoint))
        answer = json.loads(result["choices"][0]["message"]["content"])
        score = answer["scores"][0]
        if bad == "citation":
            score["evidence_ids"] = ["fabricated"]
        elif bad == "missing_citation":
            score["evidence_ids"] = []
        elif bad == "status":
            score["features"]["check_1"] = "invalid"
        elif bad == "truncated":
            result["choices"][0]["finish_reason"] = "length"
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
    monkeypatch.setattr(
        labeler, "validate_rubric_approval", lambda *args: {"approved": True}
    )
    args = dict(
        data_dir=DATA,
        output_dir=tmp_path / "output",
        run_dir=tmp_path / "run",
        rubric=rubric,
        approval=tmp_path / "approval",
        model="Qwen/Qwen3.5-9B",
        version="Qwen/Qwen3.5-9B",
        split="train",
        batch_size=4,
        token_budget=10000000,
        max_output_tokens=800,
        endpoint="https://example.invalid",
        provider_name="together",
        pilot=True,
        live=False,
    )
    first = labeler.run(**args)
    assert first == labeler.run(**args)
    assert first["requests"] == 10 and len(first["source_counts"]) == 3
    remaining = labeler.run(**{**args, "exclude_example": first["selection"]["ids"][0]})
    assert (
        remaining["requests"] == 9
        and first["selection"]["ids"][0] not in remaining["selection"]["ids"]
    )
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
        labeler.run(
            **{**args, "pilot": False}, provider=lambda *_: pytest.fail("duplicate")
        )
    assert not labeler.run(**args, provider=provider)["complete"]
    assert labeler.run(**args, provider=provider)["complete"]
    assert len(calls) == 10
    for name in ("train", "validation", "test"):
        old = [
            json.loads(x) for x in (DATA / f"{name}.jsonl").read_bytes().splitlines()
        ]
        new = [
            json.loads(x)
            for x in (args["output_dir"] / f"{name}.jsonl").read_bytes().splitlines()
        ]
        assert [r["id"] for r in old] == [r["id"] for r in new]
        for before, after in zip(old, new):
            if before["id"] not in first["selection"]["ids"] or name != "train":
                assert before == after
    rows = [
        json.loads(x)
        for x in (args["output_dir"] / "train.jsonl").read_bytes().splitlines()
    ]
    hosted = [r for r in rows if r["origin"] == "hosted_draft"]
    assert len(hosted) == 10
    train.validate_hosted_provenance(hosted, labeler.digest(rubric.read_bytes()))


def test_openai_payload_uses_completion_tokens(setup_run):
    def provider(payload, endpoint):
        assert payload["max_completion_tokens"] == 800
        assert payload["reasoning_effort"] == "none"
        assert "temperature" not in payload and "max_tokens" not in payload
        return response(payload, endpoint)

    labeler.run(**setup_run, provider=provider)


def test_http_client_identifies_application_without_exposing_key(monkeypatch):
    monkeypatch.setenv("GROQ_API_KEY", "fixture-secret")

    class Reply:
        def __enter__(self):
            return self

        def __exit__(self, *_):
            pass

        def read(self):
            return b"{}"

    def fake_urlopen(req, timeout):
        assert req.get_header("User-agent") == "IdeaValidator-T06/1.0"
        assert req.get_header("Authorization") == "Bearer fixture-secret"
        assert timeout == 120
        return Reply()

    monkeypatch.setattr(labeler.urllib.request, "urlopen", fake_urlopen)
    assert (
        labeler.http_provider({}, "https://example.invalid", key_name="GROQ_API_KEY")
        == b"{}"
    )


def test_groq_requires_free_tier_confirmation_and_uses_structured_json(setup_run):
    args = {
        **setup_run,
        "provider_name": "groq",
        "model": "qwen/qwen3.8-27b",
        "version": "qwen/qwen3.8-27b",
    }
    with pytest.raises(ValueError, match="free tier"):
        labeler.run(**args, provider=lambda *_: pytest.fail("unexpected network call"))

    def provider(payload, endpoint):
        assert payload["model"] == "qwen/qwen3.8-27b"
        assert payload["reasoning_effort"] == "none"
        assert payload["response_format"]["type"] == "json_schema"
        fmt = payload["response_format"]["json_schema"]
        assert fmt["strict"] is False
        score_schema = fmt["schema"]["properties"]["scores"]["items"]
        assert "features" in score_schema["required"]
        assert score_schema["properties"]["features"]["required"] == [
            f"check_{i}" for i in range(1, 6)
        ]
        return response(payload, endpoint)

    result = labeler.run(**args, confirm_free_tier=True, provider=provider)
    assert result["sent"] == 1 and not result["complete"]


def test_groq_gpt_oss_uses_supported_low_reasoning(setup_run):
    args = {
        **setup_run,
        "provider_name": "groq",
        "model": "openai/gpt-oss-20b",
        "version": "openai/gpt-oss-20b",
        "confirm_free_tier": True,
    }

    def provider(payload, endpoint):
        assert payload["reasoning_effort"] == "low"
        assert payload["max_tokens"] == 800
        assert payload["response_format"]["json_schema"]["strict"] is True
        return response(payload, endpoint)

    result = labeler.run(**args, provider=provider)
    assert result["sent"] == 1 and not result["complete"]


def test_cli_uses_documented_together_endpoint(monkeypatch, capsys):
    import sys

    monkeypatch.setattr(
        labeler, "run", lambda **kwargs: {"endpoint": kwargs["endpoint"]}
    )
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "hosted_labeler",
            "--data-dir",
            "data",
            "--output-dir",
            "out",
            "--run-dir",
            "run",
            "--rubric",
            "rubric",
            "--model",
            "qwen",
            "--model-version",
            "qwen",
            "--split",
            "train",
            "--batch-size",
            "1",
            "--token-budget",
            "1000",
            "--provider",
            "together",
        ],
    )
    labeler.main()
    assert (
        json.loads(capsys.readouterr().out)["endpoint"]
        == "https://api.together.ai/v1/chat/completions"
    )


def test_three_example_pilot_and_computed_scores(tmp_path, setup_run):
    args = {
        **setup_run,
        "data_dir": DATA,
        "pilot": True,
        "pilot_size": 3,
        "live": False,
    }
    result = labeler.run(**args, provider=lambda *_: pytest.fail("network call"))
    assert result["requests"] == 3
    assert result == labeler.run(**args)
    assert not args["run_dir"].exists() and not args["output_dir"].exists()
    row = next(
        json.loads(line)
        for line in (DATA / "train.jsonl").read_bytes().splitlines()
        if json.loads(line)["id"] == result["selection"]["ids"][0]
    )
    req = labeler.ScoreRequest.model_validate_json(row["messages"][1]["content"])
    payload = {
        "model": args["version"],
        "messages": [{}, {"content": row["messages"][1]["content"]}],
    }
    raw = json.loads(response(payload, ""))
    answer = json.loads(raw["choices"][0]["message"]["content"])
    for item in answer["scores"]:
        item["features"] = {
            f"check_{i}": (
                "supported" if i <= 2 else "contradicted" if i == 3 else "unknown"
            )
            for i in range(1, 6)
        }
    raw["choices"][0]["message"]["content"] = json.dumps(answer)
    scored = json.loads(
        labeler.validate_answer(json.dumps(raw).encode(), req, args["version"])
    )
    assert all(x["score"] == 3 and x["confidence"] == 0.2 for x in scored["scores"])
    answer["scores"][0]["features"]["check_3"] = "unknown"
    raw["choices"][0]["message"]["content"] = json.dumps(answer)
    abstained = json.loads(
        labeler.validate_answer(json.dumps(raw).encode(), req, args["version"])
    )["scores"][0]
    assert (
        abstained["score"] == abstained["confidence"] == 0
        and abstained["evidence_ids"] == []
    )


def test_confidence_uses_approved_coverage_tiers_and_single_source_downgrade(setup_run):
    row = next(
        json.loads(line)
        for line in (DATA / "train.jsonl").read_bytes().splitlines()
        if json.loads(line)["origin"] == "m9_rule_teacher"
    )
    req = labeler.ScoreRequest.model_validate_json(row["messages"][1]["content"])
    payload = {
        "model": setup_run["version"],
        "messages": [{}, {"content": row["messages"][1]["content"]}],
    }
    raw = json.loads(response(payload, ""))
    answer = json.loads(raw["choices"][0]["message"]["content"])
    for item in answer["scores"]:
        item["features"] = {f"check_{i}": "supported" for i in range(1, 6)}
        item["evidence_ids"] = [e.evidence_id for e in req.evidence[:2]]
    raw["choices"][0]["message"]["content"] = json.dumps(answer)
    result = json.loads(
        labeler.validate_answer(json.dumps(raw).encode(), req, setup_run["version"])
    )
    assert all(score["score"] == 5 for score in result["scores"])
    if len({e.source for e in req.evidence[:2]}) >= 2:
        assert all(score["confidence"] == 0.6 for score in result["scores"])
    else:
        assert all(score["confidence"] == 0.4 for score in result["scores"])
    assert all(
        "uncalibrated evidence-strength heuristic" in score["reason"]
        for score in result["scores"]
    )


def test_output_limit_is_enforced(setup_run):
    with pytest.raises(ValueError, match="800"):
        labeler.run(**{**setup_run, "live": False, "max_output_tokens": 801})
