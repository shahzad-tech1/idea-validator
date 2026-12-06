import json
from hashlib import sha256
from pathlib import Path

from fine_tuning.dataset import BASELINE_HASHES, FT, read_rows, validate_splits
from fine_tuning.evidence_public_scale.integrate import SELECTED, assessments
from services.shared.schemas import ScoreRequest
from services.workflow_providers import score_evidence

import pytest

# These tests verify the public-evidence data pipeline and require the full local
# research corpus; skip them in CI where the data directories are not committed.
pytestmark = pytest.mark.skipif(
    not (FT / "data/t06-public-evidence-draft").exists(),
    reason="public evidence data not available; run locally where full corpus exists",
)


def test_integrated_public_draft_preserves_splits_and_abstains():
    original = FT / 'data/t06-scorer-300-evidence'
    draft = FT / 'data/t06-public-evidence-draft'
    splits = {name: read_rows(draft / f'{name}.jsonl') for name in ('train', 'validation', 'test')}
    validate_splits(splits)
    for name in ('validation', 'test'):
        assert (draft / f'{name}.jsonl').read_bytes() == (original / f'{name}.jsonl').read_bytes()
        assert sha256((draft / f'{name}.jsonl').read_bytes()).hexdigest() == BASELINE_HASHES[name]
    before = {row['id']: row for row in read_rows(original / 'train.jsonl')}
    changed = {row['id'] for row in splits['train'] if row != before[row['id']]}
    assert changed == set(SELECTED)
    for row in splits['train']:
        if row['id'] not in changed:
            continue
        payload = json.loads(row['messages'][1]['content'])
        assert payload['evidence'][-1]['quote'] == SELECTED[row['id']][0]
        assert not row['hand_checked']
        scores = json.loads(row['messages'][2]['content'])
        assert scores == score_evidence(ScoreRequest.model_validate(payload)).model_dump(mode='json')
        assert all(score['confidence'] == 0 and not score['evidence_ids'] for score in scores['scores'])


def test_assessment_covers_each_observation_without_promoting_unreviewed():
    items = assessments()
    assert len(items) == 453
    assert len({item['observation_id'] for item in items}) == 453
    assert {item['train_example_id'] for item in items if item['disposition'] == 'integrate'} == set(SELECTED)
    assert sum(item['disposition'] == 'needs_semantic_review' for item in items) == 91
    assert sum(item['disposition'] == 'needs_provenance_and_semantic_review' for item in items) == 358


def test_expanded_draft_binds_every_selected_excerpt_and_preserves_holdouts():
    from fine_tuning.evidence_public_scale import integrate_v2

    original = FT / 'data/t06-scorer-300-evidence'
    draft = FT / 'data/t06-public-evidence-v2'
    splits = {name: read_rows(draft / f'{name}.jsonl') for name in ('train', 'validation', 'test')}
    validate_splits(splits)
    for name in ('validation', 'test'):
        assert (draft / f'{name}.jsonl').read_bytes() == (original / f'{name}.jsonl').read_bytes()
    decisions = integrate_v2.screen()
    selected = {x['train_example_id']: x for x in decisions if x['disposition'] == 'selected'}
    assert len(decisions) == 95 and len(selected) == 84
    prior = {row['id']: row for row in read_rows(original / 'train.jsonl')}
    changed = {row['id'] for row in splits['train'] if row != prior[row['id']]}
    assert changed == set(selected)
    for row in splits['train']:
        if row['id'] not in changed:
            continue
        payload = json.loads(row['messages'][1]['content'])
        assert payload['evidence'][-1]['quote'] == selected[row['id']]['quote']
        assert not row['hand_checked']
        actual = json.loads(row['messages'][2]['content'])
        assert actual == score_evidence(ScoreRequest.model_validate(payload)).model_dump(mode='json')
        assert all(s['confidence'] == 0 and not s['evidence_ids'] for s in actual['scores'])
    assessment = integrate_v2.collect.OUT / 'readme_assessment_v2.jsonl'
    manifest = json.loads((draft / 'manifest.json').read_text())
    assert sha256(assessment.read_bytes()).hexdigest() == manifest['public_evidence']['readme_assessment_sha256']
