import json
import shutil
from io import BytesIO
from pathlib import Path
from urllib.error import HTTPError

import pytest

from fine_tuning import groq_dimension_labeler as labeler
from fine_tuning import train
from fine_tuning.prepare_rubric_source import prepare
from services.shared.schemas import DIMENSION_NAMES, ScoreRequest, ScoreResponse


@pytest.fixture
def args(tmp_path):
    row = next(json.loads(line) for line in Path("fine_tuning/data/t06-scorer-300-evidence/train.jsonl").read_text(encoding="utf-8").splitlines() if json.loads(line)["origin"] == "m9_rule_teacher")
    request = tmp_path / "request.json"
    request.write_text(row["messages"][1]["content"], encoding="utf-8")
    approval = tmp_path / "approval.json"
    rubric = Path("rubrics/rubric-v1-proposed.md")
    approval.write_text(json.dumps({"rubric_sha256": labeler.digest(rubric.read_bytes()),
        "rubric_version": "rubric-v1", "reviewer_kind": "human", "reviewer": "fixture",
        "decision": "approved", "reviewed_on": "2026-01-01", "attestation_ref": "test fixture"}), encoding="utf-8")
    return dict(request_path=request, rubric=Path("rubrics/rubric-v1-proposed.md"),
                run_dir=tmp_path / "journal", output=tmp_path / "result.json",
                model="example-model", batch_size=2, token_budget=1000000,
                approval=approval, live=True, confirm_free_tier=True)


def provider(payload, _endpoint):
    dim = payload["response_format"]["json_schema"]["schema"]["properties"]["dimension"]["enum"][0]
    item = {"dimension": dim, "evidence_ids": [],
            "features": {f"check_{i}": "unknown" for i in range(1, 6)},
            "reason": "Insufficient evidence."}
    return json.dumps({"model": payload["model"], "choices": [{"finish_reason": "stop", "message": {"content": json.dumps(item)}}]}).encode()


def test_dry_run_no_writes_or_calls(args):
    result = labeler.run(**{**args, "live": False}, provider=lambda *_: pytest.fail("called provider"))
    assert result["requests"] == 6 and result["estimated_token_reservation"] > 0
    assert not args["run_dir"].exists() and not args["output"].exists()


def test_gpt_oss_requires_supported_reasoning_before_any_write(args):
    opts = {**args, "model": "openai/gpt-oss-20b"}
    with pytest.raises(ValueError, match="explicit supported reasoning"):
        labeler.run(**opts, provider=lambda *_: pytest.fail("called provider"))
    with pytest.raises(ValueError, match="explicit supported reasoning"):
        labeler.run(**{**opts, "live": False})
    assert not args["run_dir"].exists()
    estimate = labeler.run(**{**opts, "live": False}, strict_schema=True, reasoning_effort="low")
    assert estimate["requests"] == 6
    assert not args["run_dir"].exists()


def test_missing_key_does_not_reserve_request(args, monkeypatch):
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    with pytest.raises(ValueError, match="GROQ_API_KEY"):
        labeler.run(**args)
    assert not args["run_dir"].exists() and not args["output"].exists()


def test_strict_schema_is_optional_and_bound_to_new_journal(args):
    calls = []
    def fake(payload, endpoint):
        calls.append(payload)
        return provider(payload, endpoint)
    labeler.run(**args, provider=fake, strict_schema=True)
    assert all(p['response_format']['json_schema']['strict'] is True for p in calls)
    assert json.loads((args['run_dir'] / 'binding.json').read_bytes())['strict_schema'] is True
    with pytest.raises(ValueError, match='binding mismatch'):
        labeler.run(**args, provider=lambda *_: pytest.fail('called provider'))


def test_default_journal_cannot_resume_in_strict_mode(args):
    labeler.run(**args, provider=provider)
    assert 'strict_schema' not in json.loads((args['run_dir'] / 'binding.json').read_bytes())
    with pytest.raises(ValueError, match='binding mismatch'):
        labeler.run(**args, provider=lambda *_: pytest.fail('called provider'), strict_schema=True)


def test_reasoning_effort_is_bound_and_used_in_payload(args):
    calls = []
    def fake(payload, endpoint):
        calls.append(payload)
        return provider(payload, endpoint)
    labeler.run(**args, provider=fake, strict_schema=True, reasoning_effort='low')
    assert all(p['reasoning_effort'] == 'low' for p in calls)
    assert json.loads((args['run_dir'] / 'binding.json').read_bytes())['reasoning_effort'] == 'low'
    with pytest.raises(ValueError, match='binding mismatch'):
        labeler.run(**args, provider=lambda *_: pytest.fail('called provider'), strict_schema=True)


def test_prompt_v2_is_bound_and_preserves_legacy_journals(args):
    calls = []
    def fake(payload, endpoint):
        calls.append(payload)
        return provider(payload, endpoint)
    labeler.run(**args, provider=fake, prompt_v2=True)
    assert all('Do not infer use or spending from development alone' in p['messages'][0]['content'] for p in calls)
    assert json.loads((args['run_dir'] / 'binding.json').read_bytes())['prompt_v2'] is True
    with pytest.raises(ValueError, match='binding mismatch'):
        labeler.run(**args, provider=lambda *_: pytest.fail('called provider'))


def check_provider(payload, _endpoint):
    dim = payload['response_format']['json_schema']['schema']['properties']['dimension']['enum'][0]
    request = json.loads(payload['messages'][1]['content'])
    evidence_id = request['evidence'][0]['evidence_id']
    checks = {f'check_{i}': {'status': 'supported' if i <= 3 else 'unknown',
                             'evidence_ids': [evidence_id] if i <= 3 else [],
                             'reason': f'Assessment {i}' if i <= 3 else ''} for i in range(1, 6)}
    item = {'dimension': dim, 'checks': checks, 'reason': 'Limited coverage.'}
    return json.dumps({'model': payload['model'], 'choices': [{'finish_reason': 'stop',
                       'message': {'content': json.dumps(item)}}]}).encode()


def test_check_evidence_roundtrip_and_version_binding(args, tmp_path):
    source = Path('fine_tuning/data/t06-scorer-300-evidence')
    original = next(json.loads(line) for line in (source / 'train.jsonl').read_bytes().splitlines()
                    if json.loads(line)['origin'] == 'm9_rule_teacher')
    labeler.run(**{**args, 'batch_size': 2}, provider=check_provider, check_evidence_v1=True, strict_schema=True)
    with pytest.raises(ValueError, match='binding mismatch'):
        labeler.run(**args, provider=lambda *_: pytest.fail('called provider'), strict_schema=True)
    labeler.run(**{**args, 'batch_size': 6}, provider=check_provider, check_evidence_v1=True, strict_schema=True)
    result = ScoreResponse.model_validate_json(args['output'].read_text())
    assert all(score.score == 3 and 'check_1 (supported): Assessment 1 [evidence:' in score.reason for score in result.scores)
    output = tmp_path / 'checks-dataset'
    labeler.export_dataset(source_dir=source, example_id=original['id'], rubric=args['rubric'], approval=args['approval'],
                           run_dir=args['run_dir'], output_dir=output)
    row = next(json.loads(line) for line in (output / 'train.jsonl').read_bytes().splitlines() if json.loads(line)['id'] == original['id'])
    rubric = args['rubric'].read_bytes()
    train.validate_hosted_provenance([row], labeler.digest(rubric), rubric.decode(),
                                     train.validate_rubric_approval(args['rubric'], args['approval']))
    recorded = args['run_dir'] / f'{DIMENSION_NAMES[0]}.response.json'
    recorded.write_bytes(recorded.read_bytes() + b' ')
    with pytest.raises(ValueError, match='response hash mismatch'):
        train.validate_hosted_provenance([row], labeler.digest(rubric), rubric.decode(),
                                         train.validate_rubric_approval(args['rubric'], args['approval']))


def test_check_evidence_abstention_retains_assessed_details(args):
    request = ScoreRequest.model_validate_json(args['request_path'].read_text())
    payload = labeler._payload(args['request_path'].read_text(), args['rubric'].read_text(encoding='utf-8'),
                               DIMENSION_NAMES[0], args['model'], 800, check_evidence_v1=True)
    envelope = json.loads(check_provider(payload, ''))
    item = json.loads(envelope['choices'][0]['message']['content'])
    for i in (2, 3):
        item['checks'][f'check_{i}'] = {'status': 'unknown', 'evidence_ids': [], 'reason': ''}
    envelope['choices'][0]['message']['content'] = json.dumps(item)
    compact = labeler._parse(json.dumps(envelope).encode(), request, args['model'], DIMENSION_NAMES[0], True)
    assert compact['features']['check_1'] == 'supported'
    assert request.evidence[0].evidence_id in compact['reason']


@pytest.mark.parametrize('change', ['missing_id', 'unknown_id', 'missing_reason', 'unknown_citation', 'missing_check'])
def test_check_evidence_rejects_invalid_check(args, change):
    request = ScoreRequest.model_validate_json(args['request_path'].read_text())
    payload = labeler._payload(args['request_path'].read_text(), args['rubric'].read_text(encoding='utf-8'),
                               DIMENSION_NAMES[0], args['model'], 800, check_evidence_v1=True)
    envelope = json.loads(check_provider(payload, ''))
    item = json.loads(envelope['choices'][0]['message']['content'])
    if change == 'missing_id': item['checks']['check_1']['evidence_ids'] = []
    if change == 'unknown_id': item['checks']['check_1']['evidence_ids'] = ['not-supplied']
    if change == 'missing_reason': item['checks']['check_1']['reason'] = '  '
    if change == 'unknown_citation': item['checks']['check_4']['evidence_ids'] = [request.evidence[0].evidence_id]
    if change == 'missing_check': del item['checks']['check_5']
    envelope['choices'][0]['message']['content'] = json.dumps(item)
    with pytest.raises(ValueError, match='check-level'):
        labeler._parse(json.dumps(envelope).encode(), request, args['model'], DIMENSION_NAMES[0], True)


@pytest.mark.parametrize("reasoning_effort", ["none", "low"])
def test_strict_schema_journal_exports_with_provenance(args, tmp_path, reasoning_effort):
    source = Path('fine_tuning/data/t06-scorer-300-evidence')
    original = next(json.loads(line) for line in (source / 'train.jsonl').read_bytes().splitlines()
                    if json.loads(line)['origin'] == 'm9_rule_teacher')
    labeler.run(**{**args, 'batch_size': 6}, provider=provider, strict_schema=True,
                reasoning_effort=reasoning_effort)
    output = tmp_path / 'strict-dataset'
    labeler.export_dataset(source_dir=source, example_id=original['id'], rubric=args['rubric'], approval=args['approval'],
                           run_dir=args['run_dir'], output_dir=output)
    row = next(json.loads(line) for line in (output / 'train.jsonl').read_bytes().splitlines()
               if json.loads(line)['id'] == original['id'])
    rubric = args['rubric'].read_bytes()
    train.validate_hosted_provenance([row], labeler.digest(rubric), rubric.decode(),
                                     train.validate_rubric_approval(args['rubric'], args['approval']))
    recorded_path = args['run_dir'] / f'{DIMENSION_NAMES[0]}.request.json'
    recorded = json.loads(recorded_path.read_bytes())
    recorded['payload']['response_format']['json_schema']['strict'] = False
    recorded_path.write_text(json.dumps(recorded), encoding='utf-8')
    with pytest.raises(ValueError, match='request mismatch'):
        train.validate_hosted_provenance([row], labeler.digest(rubric), rubric.decode(),
                                         train.validate_rubric_approval(args['rubric'], args['approval']))


def test_prepared_rubric_source_preserves_splits_and_dimension_provenance(args, tmp_path):
    source = Path('fine_tuning/data/t06-scorer-300-evidence')
    prepared = tmp_path / 'prepared'
    prepare(source, prepared, args['rubric'], args['approval'])
    for split in ('validation', 'test'):
        assert (prepared / f'{split}.jsonl').read_bytes() == (source / f'{split}.jsonl').read_bytes()
    original = next(json.loads(line) for line in (source / 'train.jsonl').read_bytes().splitlines()
                    if json.loads(line)['origin'] == 'm9_rule_teacher')
    row = next(json.loads(line) for line in (prepared / 'train.jsonl').read_bytes().splitlines()
               if json.loads(line)['id'] == original['id'])
    assert row['messages'][1:] == original['messages'][1:]
    assert 'Do not calculate scores' not in row['messages'][0]['content']
    assert '## demand_pain' in row['messages'][0]['content']
    assert row['content_sha256'] == labeler.digest(labeler.canonical(row['messages']).encode())
    assert row['content_sha256'] != original['content_sha256'] and not row['hand_checked']
    assert not row.get('review_decision')
    labeler.run(**{**args, 'batch_size': 6}, provider=provider)
    output = tmp_path / 'exported'
    labeler.export_dataset(source_dir=prepared, example_id=row['id'], rubric=args['rubric'], approval=args['approval'],
                           run_dir=args['run_dir'], output_dir=output)
    exported = next(json.loads(line) for line in (output / 'train.jsonl').read_bytes().splitlines()
                    if json.loads(line)['id'] == row['id'])
    assert exported['messages'][:2] == row['messages'][:2]
    rubric = args['rubric'].read_bytes()
    train.validate_hosted_provenance([exported], labeler.digest(rubric), rubric.decode(),
                                     train.validate_rubric_approval(args['rubric'], args['approval']))


def test_resume_and_combine(args):
    calls = []
    def fake(payload, endpoint):
        calls.append(payload)
        return provider(payload, endpoint)
    assert not labeler.run(**args, provider=fake)["complete"]
    assert not labeler.run(**args, provider=fake)["complete"]
    assert labeler.run(**args, provider=fake)["complete"]
    assert len(calls) == 6
    for dimension in DIMENSION_NAMES:
        timing = json.loads((args["run_dir"] / f"{dimension}.timing.json").read_bytes())
        assert timing["elapsed_seconds"] >= 0
    response = ScoreResponse.model_validate_json(args["output"].read_text())
    assert [s.dimension for s in response.scores] == list(DIMENSION_NAMES)
    assert all(s.confidence == 0 for s in response.scores)
    assert all(sum(f"## {d}\n" in p["messages"][0]["content"] for d in DIMENSION_NAMES) == 1 for p in calls)


def test_uncertain_or_invalid_never_resent(args):
    def fail(*_):
        raise TimeoutError()
    with pytest.raises(TimeoutError):
        labeler.run(**args, provider=fail)
    with pytest.raises(RuntimeError, match="uncertain"):
        labeler.run(**args, provider=lambda *_: pytest.fail("resent"))
    assert not args["output"].exists()


def test_rate_limit_is_recorded_and_never_retried(args):
    def fail(*_):
        raise HTTPError("https://example.invalid", 429, "rate limited", {"Retry-After": "90"}, BytesIO(b"quota"))
    with pytest.raises(RuntimeError, match="HTTP 429"):
        labeler.run(**args, provider=fail)
    error = json.loads((args["run_dir"] / f"{DIMENSION_NAMES[0]}.http-error.json").read_bytes())
    assert error["status"] == 429 and error["retry_after"] == "90"
    assert error["body"] == "quota" and error["elapsed_seconds"] >= 0
    with pytest.raises(RuntimeError, match="uncertain"):
        labeler.run(**args, provider=lambda *_: pytest.fail("resent"))


def test_wrong_dimension_and_changed_binding(args):
    def wrong(payload, endpoint):
        envelope = json.loads(provider(payload, endpoint))
        item = json.loads(envelope["choices"][0]["message"]["content"])
        item["dimension"] = "risk"
        envelope["choices"][0]["message"]["content"] = json.dumps(item)
        return json.dumps(envelope).encode()
    with pytest.raises(ValueError, match="wrong dimension"):
        labeler.run(**args, provider=wrong)
    with pytest.raises(ValueError, match="wrong dimension"):
        labeler.run(**args, provider=lambda *_: pytest.fail("resent"))
    with pytest.raises(ValueError, match="binding mismatch"):
        labeler.run(**{**args, "model": "different"}, provider=lambda *_: pytest.fail("called"))


def test_provider_checks_object_is_rejected_and_not_resent(args):
    # The observed pilot returned this shape despite the compact schema request.
    def wrong_shape(payload, endpoint):
        envelope = json.loads(provider(payload, endpoint))
        dim = payload["response_format"]["json_schema"]["schema"]["properties"]["dimension"]["enum"][0]
        item = {"dimension": dim, "checks": {str(i): {"status": "unknown", "evidence_ids": [],
                                                      "reason": "No evidence."} for i in range(1, 6)}}
        envelope["choices"][0]["message"]["content"] = json.dumps(item)
        return json.dumps(envelope).encode()
    with pytest.raises(ValueError, match="requested compact schema"):
        labeler.run(**args, provider=wrong_shape)
    with pytest.raises(ValueError, match="requested compact schema"):
        labeler.run(**args, provider=lambda *_: pytest.fail("resent"))


def test_scored_checks_and_citations_are_validated(args):
    def scored(payload, endpoint):
        envelope = json.loads(provider(payload, endpoint))
        item = json.loads(envelope["choices"][0]["message"]["content"])
        evidence = json.loads(payload["messages"][1]["content"])["evidence"]
        item["evidence_ids"] = [evidence[0]["evidence_id"]]
        item["features"].update(check_1="supported", check_2="supported", check_3="contradicted")
        envelope["choices"][0]["message"]["content"] = json.dumps(item)
        return json.dumps(envelope).encode()
    labeler.run(**{**args, "batch_size": 6}, provider=scored)
    scores = ScoreResponse.model_validate_json(args["output"].read_text()).scores
    assert all(s.score == 3 and s.confidence == 0.2 and s.evidence_ids for s in scores)


def test_budget_stops_before_request(args):
    result = labeler.run(**{**args, "token_budget": 1}, provider=lambda *_: pytest.fail("called provider"))
    assert result["sent"] == 0 and not result["complete"]


def test_selected_dimension_runs_first_without_repeating_it(args):
    calls = []
    def fake(payload, endpoint):
        calls.append(payload['response_format']['json_schema']['schema']['properties']['dimension']['enum'][0])
        return provider(payload, endpoint)
    opts = {**args, 'batch_size': 1, 'first_dimension': 'feasibility'}
    for _ in range(6):
        labeler.run(**opts, provider=fake)
    assert calls[0] == 'feasibility'
    assert len(calls) == len(set(calls)) == 6
    assert args['output'].exists()


def test_dataset_export_and_training_provenance(args, tmp_path):
    source = Path("fine_tuning/data/t06-scorer-300-evidence").resolve()
    original = next(json.loads(line) for line in (source / "train.jsonl").read_text(encoding="utf-8").splitlines()
                    if json.loads(line)["origin"] == "m9_rule_teacher")
    labeler.run(**{**args, "batch_size": 6}, provider=provider)
    journal_before = {p.name: p.read_bytes() for p in args["run_dir"].iterdir()}
    output = tmp_path / "dataset"
    labeler.export_dataset(source_dir=source, example_id=original["id"], rubric=args["rubric"], approval=args["approval"],
                           run_dir=args["run_dir"], output_dir=output)
    assert journal_before == {p.name: p.read_bytes() for p in args["run_dir"].iterdir()}
    assert (output / "validation.jsonl").read_bytes() == (source / "validation.jsonl").read_bytes()
    assert (output / "test.jsonl").read_bytes() == (source / "test.jsonl").read_bytes()
    rows = [json.loads(line) for line in (output / "train.jsonl").read_bytes().splitlines()]
    row = next(row for row in rows if row["id"] == original["id"])
    assert row["origin"] == "hosted_draft" and row["hand_checked"] is False
    generation = row["provenance"]["generation"]
    assert generation["rubric_version"] == "rubric-v1"
    assert generation["label_generation_date_utc"] is None
    assert all(value is None for value in generation["token_totals"].values())
    assert all(item["validation"]["status"] == "passed" and item["generated_at_utc"] is None
               for item in generation["dimensions"].values())
    rubric_text = args["rubric"].read_bytes().decode("utf-8")
    rubric_hash = labeler.digest(rubric_text.encode())
    train.validate_hosted_provenance([row], rubric_hash, rubric_text, train.validate_rubric_approval(args["rubric"], args["approval"]))
    generation["dimensions"]["risk"]["validation"]["status"] = "failed"
    with pytest.raises(ValueError, match="generation metadata mismatch"):
        train.validate_hosted_provenance([row], rubric_hash, rubric_text, train.validate_rubric_approval(args["rubric"], args["approval"]))
    generation["dimensions"]["risk"]["validation"]["status"] = "passed"
    row["messages"][-1]["content"] = '{"scores": []}'
    with pytest.raises(ValueError, match="differs"):
        train.validate_hosted_provenance([row], rubric_hash, rubric_text, train.validate_rubric_approval(args["rubric"], args["approval"]))
    row["hand_checked"] = True
    train.validate_hosted_provenance([row], rubric_hash, rubric_text, train.validate_rubric_approval(args["rubric"], args["approval"]))
    response = args["run_dir"] / "risk.response.json"
    response.write_bytes(response.read_bytes() + b" ")
    with pytest.raises(ValueError, match="response hash mismatch"):
        train.validate_hosted_provenance([row], rubric_hash, rubric_text, train.validate_rubric_approval(args["rubric"], args["approval"]))
    with pytest.raises(FileExistsError):
        labeler.export_dataset(source_dir=source, example_id=original["id"], rubric=args["rubric"], approval=args["approval"],
                               run_dir=args["run_dir"], output_dir=output)


def test_dataset_export_rejects_changed_request(args, tmp_path):
    source = Path("fine_tuning/data/t06-scorer-300-evidence")
    original = next(json.loads(line) for line in (source / "train.jsonl").read_text(encoding="utf-8").splitlines()
                    if json.loads(line)["origin"] == "m9_rule_teacher")
    labeler.run(**{**args, "batch_size": 6}, provider=provider)
    path = args["run_dir"] / "risk.request.json"
    recorded = json.loads(path.read_bytes())
    recorded["payload"]["messages"][0]["content"] += " changed"
    path.write_text(json.dumps(recorded), encoding="utf-8")
    with pytest.raises(ValueError, match="request mismatch"):
        labeler.export_dataset(source_dir=source, example_id=original["id"], rubric=args["rubric"], approval=args["approval"],
                               run_dir=args["run_dir"], output_dir=tmp_path / "dataset")
    assert not (tmp_path / "dataset").exists()


def test_dataset_provenance_rejects_changed_source(args, tmp_path):
    source = tmp_path / "source"
    source.mkdir()
    for name in ("train", "validation", "test"):
        shutil.copyfile(Path("fine_tuning/data/t06-scorer-300-evidence") / f"{name}.jsonl", source / f"{name}.jsonl")
    original = next(json.loads(line) for line in (source / "train.jsonl").read_text(encoding="utf-8").splitlines()
                    if json.loads(line)["origin"] == "m9_rule_teacher")
    labeler.run(**{**args, "batch_size": 6}, provider=provider)
    output = tmp_path / "dataset"
    labeler.export_dataset(source_dir=source, example_id=original["id"], rubric=args["rubric"], approval=args["approval"],
                           run_dir=args["run_dir"], output_dir=output)
    row = next(json.loads(line) for line in (output / "train.jsonl").read_bytes().splitlines()
               if json.loads(line)["id"] == original["id"])
    with (source / "test.jsonl").open("ab") as stream:
        stream.write(b"\n")
    rubric = args["rubric"].read_bytes()
    with pytest.raises(ValueError, match="source dataset mismatch"):
        train.validate_hosted_provenance([row], labeler.digest(rubric), rubric.decode("utf-8"), train.validate_rubric_approval(args["rubric"], args["approval"]))


def test_approval_must_match_journal_and_training(args, tmp_path):
    source = Path("fine_tuning/data/t06-scorer-300-evidence")
    original = next(json.loads(line) for line in (source / "train.jsonl").read_text(encoding="utf-8").splitlines()
                    if json.loads(line)["origin"] == "m9_rule_teacher")
    labeler.run(**{**args, "batch_size": 6}, provider=provider)
    output = tmp_path / "dataset"
    labeler.export_dataset(source_dir=source, example_id=original["id"], rubric=args["rubric"], approval=args["approval"],
                           run_dir=args["run_dir"], output_dir=output)
    row = next(json.loads(line) for line in (output / "train.jsonl").read_bytes().splitlines()
               if json.loads(line)["id"] == original["id"])
    rubric = args["rubric"].read_bytes()
    binding = train.validate_rubric_approval(args["rubric"], args["approval"])
    with pytest.raises(ValueError, match="validated rubric approval"):
        train.validate_hosted_provenance([row], labeler.digest(rubric), rubric.decode(), None)
    other = tmp_path / "other-approval.json"
    approval = json.loads(args["approval"].read_bytes())
    approval["reviewer"] = "another fixture"
    other.write_text(json.dumps(approval), encoding="utf-8")
    other_binding = train.validate_rubric_approval(args["rubric"], other)
    with pytest.raises(ValueError, match="does not match training approval"):
        train.validate_hosted_provenance([row], labeler.digest(rubric), rubric.decode(), other_binding)
    with pytest.raises(ValueError, match="does not match training approval"):
        labeler.export_dataset(source_dir=source, example_id=original["id"], rubric=args["rubric"], approval=other,
                               run_dir=args["run_dir"], output_dir=tmp_path / "rejected")
    assert not (tmp_path / "rejected").exists()
    journal_binding_path = args["run_dir"] / "binding.json"
    journal_binding = json.loads(journal_binding_path.read_bytes())
    journal_binding.pop("rubric_approval")
    journal_binding_path.write_text(json.dumps(journal_binding), encoding="utf-8")
    row["provenance"]["journal_binding"] = journal_binding
    with pytest.raises(ValueError, match="does not match training approval"):
        train.validate_hosted_provenance([row], labeler.digest(rubric), rubric.decode(), binding)


def test_enriched_source_round_trip_with_pilot_input(args, tmp_path):
    source = Path("fine_tuning/data/t06-scorer-300-evidence")
    request = Path("fine_tuning/evidence_pilot_public/openapi.request.json")
    example_id = "a93404eb4d8c1b2c265d22dd"
    original = next(json.loads(line) for line in (source / "train.jsonl").read_bytes().splitlines()
                    if json.loads(line)["id"] == example_id)
    enriched = tmp_path / "enriched"
    with pytest.raises(ValueError, match="preserve original request"):
        labeler.prepare_enriched_source(source_dir=source, example_id=example_id, request_path=request, output_dir=enriched)
    labeler.prepare_enriched_source(source_dir=source, example_id=example_id, request_path=request, output_dir=enriched,
                                    allow_evidence_corrections=True)
    assert (enriched / "test.jsonl").read_bytes() == (source / "test.jsonl").read_bytes()
    assert (enriched / "validation.jsonl").read_bytes() == (source / "validation.jsonl").read_bytes()
    row = next(json.loads(line) for line in (enriched / "train.jsonl").read_bytes().splitlines()
               if json.loads(line)["id"] == example_id)
    assert row["messages"][1]["content"] == request.read_text(encoding="utf-8")
    assert not row["hand_checked"]
    review = {"example_id": example_id, "content_sha256": original["content_sha256"], "reviewer_kind": "human",
              "reviewer": "fixture", "note": "reviewed", "decision": "accepted", "reviewed_on": "2026-01-01",
              "attestation_ref": "fixture"}
    review_file = tmp_path / "review.jsonl"
    review_file.write_text(json.dumps(review) + "\n", encoding="utf-8")
    from fine_tuning.dataset import apply_reviews
    with pytest.raises(ValueError, match="stale review"):
        apply_reviews([row], review_file, "human")
    labeler.run(**{**args, "request_path": request, "batch_size": 6}, provider=provider)
    with pytest.raises(ValueError, match="source row mismatch|journal binding mismatch"):
        labeler.export_dataset(source_dir=source, example_id=example_id, rubric=args["rubric"], approval=args["approval"],
                               run_dir=args["run_dir"], output_dir=tmp_path / "wrong")
    output = tmp_path / "export"
    labeler.export_dataset(source_dir=enriched, example_id=example_id, rubric=args["rubric"], approval=args["approval"],
                           run_dir=args["run_dir"], output_dir=output)
    row = next(json.loads(line) for line in (output / "train.jsonl").read_bytes().splitlines()
               if json.loads(line)["id"] == example_id)
    rubric = args["rubric"].read_bytes()
    train.validate_hosted_provenance([row], labeler.digest(rubric), rubric.decode(),
                                     train.validate_rubric_approval(args["rubric"], args["approval"]))
    review["content_sha256"] = row["content_sha256"]
    review_file.write_text(json.dumps(review) + "\n", encoding="utf-8")
    row["provenance"]["model"] = "changed metadata"
    assert apply_reviews([row], review_file, "human") == 1
    with pytest.raises(ValueError, match="journal binding mismatch"):
        train.validate_hosted_provenance([row], labeler.digest(rubric), rubric.decode(),
                                         train.validate_rubric_approval(args["rubric"], args["approval"]))


def test_enriched_source_rejects_changed_idea(args, tmp_path):
    source = Path("fine_tuning/data/t06-scorer-300-evidence")
    request = json.loads(Path("fine_tuning/evidence_pilot_public/openapi.request.json").read_text(encoding="utf-8"))
    request["idea"]["text"] = "A different idea"
    path = tmp_path / "changed.json"
    path.write_text(json.dumps(request), encoding="utf-8")
    with pytest.raises(ValueError, match="preserve original request"):
        labeler.prepare_enriched_source(source_dir=source, example_id="a93404eb4d8c1b2c265d22dd",
                                        request_path=path, output_dir=tmp_path / "output", allow_evidence_corrections=True)
    assert not (tmp_path / "output").exists()


def test_enriched_source_rejects_held_out_evidence(args, tmp_path):
    source = Path("fine_tuning/data/t06-scorer-300-evidence")
    held = next(json.loads(line) for line in (source / "test.jsonl").read_bytes().splitlines()
                if json.loads(json.loads(line)["messages"][1]["content"]).get("evidence"))
    held_evidence = json.loads(held["messages"][1]["content"])["evidence"][0]
    request = json.loads(Path("fine_tuning/evidence_pilot_public/openapi.request.json").read_text(encoding="utf-8"))
    request["evidence"][-1]["url"] = held_evidence["url"]
    path = tmp_path / "overlap.json"
    path.write_text(json.dumps(request), encoding="utf-8")
    with pytest.raises(ValueError, match="shared evidence across splits"):
        labeler.prepare_enriched_source(source_dir=source, example_id="a93404eb4d8c1b2c265d22dd",
                                        request_path=path, output_dir=tmp_path / "output", allow_evidence_corrections=True)
    assert not (tmp_path / "output").exists()


def test_provider_usage_and_generation_dates_are_bound_to_envelopes(args, tmp_path):
    source = Path("fine_tuning/data/t06-scorer-300-evidence")
    original = next(json.loads(line) for line in (source / "train.jsonl").read_bytes().splitlines()
                    if json.loads(line)["origin"] == "m9_rule_teacher")
    def reported(payload, endpoint):
        envelope = json.loads(provider(payload, endpoint))
        envelope["created"] = 1767225600
        envelope["usage"] = {"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15}
        return json.dumps(envelope).encode()
    labeler.run(**{**args, "batch_size": 6}, provider=reported)
    output = tmp_path / "dataset"
    labeler.export_dataset(source_dir=source, example_id=original["id"], rubric=args["rubric"], approval=args["approval"],
                           run_dir=args["run_dir"], output_dir=output)
    row = next(json.loads(line) for line in (output / "train.jsonl").read_bytes().splitlines()
               if json.loads(line)["id"] == original["id"])
    generation = row["provenance"]["generation"]
    assert generation["label_generation_date_utc"] == "2026-01-01"
    assert generation["token_totals"] == {"prompt_tokens": 60, "completion_tokens": 30, "total_tokens": 90}
    assert generation["dimensions"]["risk"]["generated_at_utc"] == "2026-01-01T00:00:00Z"
    rubric = args["rubric"].read_bytes()
    approval = train.validate_rubric_approval(args["rubric"], args["approval"])
    train.validate_hosted_provenance([row], labeler.digest(rubric), rubric.decode(), approval)
    generation["dimensions"]["risk"]["tokens"]["total_tokens"] = 999
    with pytest.raises(ValueError, match="generation metadata mismatch"):
        train.validate_hosted_provenance([row], labeler.digest(rubric), rubric.decode(), approval)


def test_partial_or_invalid_provider_metadata():
    partial = labeler._response_metadata(json.dumps({"usage": {"prompt_tokens": 7}}).encode())
    assert partial["generated_at_utc"] is None
    assert partial["tokens"] == {"prompt_tokens": 7, "completion_tokens": None, "total_tokens": None}
    for bad in ({"usage": {"total_tokens": -1}}, {"usage": {"prompt_tokens": True}}, {"created": "2026-01-01"}):
        with pytest.raises(ValueError, match="invalid provider"):
            labeler._response_metadata(json.dumps(bad).encode())
