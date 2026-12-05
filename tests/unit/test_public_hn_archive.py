import json

import pytest

from fine_tuning.evidence_public_scale.archive_hn import compare
from fine_tuning.evidence_public_scale.triage_hn import triage


def observation(comment_id="2", text="I use this tool", author="reader"):
    return {
        "id": "synthetic",
        "url": f"https://news.ycombinator.com/item?id={comment_id}",
        "source_url": "https://news.ycombinator.com/item?id=1",
        "text": text,
        "author": author,
        "published": "2020-01-01T00:00:00.000Z",
    }


def body(**updates):
    child = {
        "id": 2,
        "parent_id": 1,
        "text": "<p>I use this tool</p>",
        "author": "reader",
        "created_at": "2020-01-01T00:00:00.000Z",
    }
    child.update(updates)
    return json.dumps({"id": 1, "children": [child]}).encode()


def test_comment_id_text_attribution_and_parent_are_checked():
    assert (
        compare(body(), [observation()])[0]["outcome"]
        == "matched_normalized_text_and_attribution"
    )
    assert (
        compare(body(text="different"), [observation()])[0]["outcome"]
        == "text_mismatch"
    )
    assert (
        compare(body(author="other"), [observation()])[0]["outcome"]
        == "attribution_mismatch"
    )
    assert (
        compare(body(parent_id=9), [observation()])[0]["outcome"] == "parent_mismatch"
    )
    assert compare(body(id=3), [observation()])[0]["outcome"] == "missing_or_deleted"
    with pytest.raises(ValueError, match="thread ID"):
        compare(json.dumps({"id": 9, "children": []}).encode(), [observation()])


def test_unverified_triage_has_no_promoted_records():
    decisions, _ = triage()
    assert len(decisions) == len({x["observation_id"] for x in decisions}) == 300
    assert all(x["disposition"].startswith("unverified_") for x in decisions)


def test_hn_draft_uses_only_verified_selected_comments_and_preserves_holdouts():
    from fine_tuning.dataset import FT, read_rows, validate_splits
    from fine_tuning.evidence_public_scale import integrate_hn
    from services.shared.schemas import ScoreRequest
    from services.workflow_providers import score_evidence

    decisions, _ = integrate_hn.decisions()
    selected = {
        item["train_example_id"]: item
        for item in decisions
        if item["disposition"] == "selected"
    }
    assert len(selected) == len(integrate_hn.SELECTED)
    base = FT / "data/t06-public-evidence-v2"
    draft = FT / "data/t06-public-hn-evidence"
    splits = {
        name: read_rows(draft / f"{name}.jsonl")
        for name in ("train", "validation", "test")
    }
    validate_splits(splits)
    for name in ("validation", "test"):
        assert (draft / f"{name}.jsonl").read_bytes() == (
            base / f"{name}.jsonl"
        ).read_bytes()
    before = {row["id"]: row for row in read_rows(base / "train.jsonl")}
    assert {row["id"] for row in splits["train"] if row != before[row["id"]]} == set(
        selected
    )
    for row in splits["train"]:
        if row["id"] not in selected:
            continue
        payload = json.loads(row["messages"][1]["content"])
        assert payload["evidence"][-1]["quote"] == selected[row["id"]]["quote"]
        assert not row["hand_checked"]
        actual = json.loads(row["messages"][2]["content"])
        assert actual == score_evidence(
            ScoreRequest.model_validate(payload)
        ).model_dump(mode="json")
        assert all(
            score["confidence"] == 0 and not score["evidence_ids"]
            for score in actual["scores"]
        )


def test_expanded_hn_review_and_draft_are_content_bound():
    from hashlib import sha256

    from fine_tuning.dataset import FT, read_rows, validate_splits
    from fine_tuning.evidence_public_scale import integrate_hn_review as reviewed
    from services.shared.schemas import ScoreRequest
    from services.workflow_providers import score_evidence

    decisions, _ = reviewed.decisions()
    selected = [x for x in decisions if x["disposition"] == "additional_selected"]
    assert len(decisions) == 285 and len(selected) == 18
    assert len({x["observation_id"] for x in decisions}) == 285
    base = FT / "data/t06-public-hn-evidence"
    draft = FT / "data/t06-public-hn-context-corrected-v2-final"
    splits = {
        name: read_rows(draft / f"{name}.jsonl")
        for name in ("train", "validation", "test")
    }
    validate_splits(splits)
    for name in ("validation", "test"):
        assert (draft / f"{name}.jsonl").read_bytes() == (
            base / f"{name}.jsonl"
        ).read_bytes()
    before = {row["id"]: row for row in read_rows(base / "train.jsonl")}
    selected_ids = {x["train_example_id"] for x in selected}
    assert {r["id"] for r in splits["train"] if r != before[r["id"]]} == selected_ids
    for row in splits["train"]:
        if row["id"] not in selected_ids:
            continue
        payload = json.loads(row["messages"][1]["content"])
        quotes = {item["evidence_id"]: item["quote"] for item in payload["evidence"]}
        for item in selected:
            if item["train_example_id"] == row["id"]:
                assert quotes["hn:" + item["observation_id"]] == item["quote"]
        assert not row["hand_checked"]
        answer = json.loads(row["messages"][2]["content"])
        assert answer == score_evidence(
            ScoreRequest.model_validate(payload)
        ).model_dump(mode="json")
        assert all(
            s["confidence"] == 0 and not s["evidence_ids"] for s in answer["scores"]
        )
    manifest = json.loads((draft / "manifest.json").read_text())
    review_path = (
        reviewed.archive_hn.OUT / "relevance_review_context_corrected_v2.jsonl"
    )
    assert (
        manifest["public_evidence"]["review_sha256"]
        == sha256(review_path.read_bytes()).hexdigest()
    )
    assert all("reason" not in item for item in decisions)
    by_id = {item["observation_id"]: item for item in selected}
    for key, phrase in {
        "653b53568f50114bfaf06a5c": "without my permission",
        "7e6ca7cd91740bd97579a581": "it seems like there are only",
        "6c0896ddd5954cc89bfbb28f": "peer-peer chat using WebRTC",
        "862e9b1d678c2ba929c849bc": "I almost built a slightly similar website as a side project, but never found the time to actually do it. The idea was similar",
        "1c1f415e19e49c1ea3d52b1c": "Cherries are not",
        "ef174cc485418dd1335bfdaf": "Southern Indiana zip code",
        "c8438ecb26bdbf08d75ee15a": "vegetarian button",
    }.items():
        assert phrase in by_id[key]["quote"]
