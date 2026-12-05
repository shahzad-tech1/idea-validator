import json
from pathlib import Path

import pytest

from scripts.docs.build_kb_cards import build
from services.shared.schemas import SearchRequest, StudentProfile
from services.workflow_providers import (
    GenerateRequest,
    generate_ideas,
    search_cards,
)

KB = Path(__file__).resolve().parents[2] / "data" / "kb"


def test_snapshot_build_matches_application_cards_and_search(monkeypatch):
    snapshot = (KB / "snapshot.jsonl").read_bytes()
    manifest = json.loads((KB / "sources.json").read_text(encoding="utf-8"))
    output = build(snapshot, manifest)
    assert output == (KB / "cards.jsonl").read_bytes()
    monkeypatch.setenv("KB_CARDS_PATH", str(KB / "cards.jsonl"))
    result = search_cards(SearchRequest(query="electronics manufacturing", top_k=20))
    assert any(
        item.url == "https://www.ycombinator.com/companies/circuithub"
        for item in result.results
    )


def test_snapshot_checksum_rejects_changes():
    manifest = json.loads((KB / "sources.json").read_text(encoding="utf-8"))
    with pytest.raises(ValueError, match="checksum"):
        build((KB / "snapshot.jsonl").read_bytes() + b" ", manifest)


def test_education_niche_excludes_generic_platform_only_matches(monkeypatch):
    monkeypatch.setenv("KB_CARDS_PATH", str(KB / "cards.jsonl"))
    query = "education platform for students"
    result = search_cards(SearchRequest(query=query, top_k=20))
    urls = {item.url for item in result.results}
    assert "https://github.com/oppia/oppia" in urls
    assert "https://www.ycombinator.com/companies/wepay" not in urls
    assert "https://www.ycombinator.com/companies/flexport" not in urls
    assert all(
        any(term in item.quote.lower() for term in ("education", "student"))
        for item in result.results
    )
    profile = StudentProfile(
        user_id="test",
        profile_version=1,
        hours_per_week=10,
        weeks_available=8,
        team_size=1,
    )
    ideas = generate_ideas(
        GenerateRequest(query=query, evidence=result.results, profile=profile)
    )
    assert ideas.ideas
    assert all(
        "wepay" not in idea.summary.lower() and "flexport" not in idea.summary.lower()
        for idea in ideas.ideas
    )
    assert len({idea.title for idea in ideas.ideas}) == len(ideas.ideas)
    for idea in ideas.ideas:
        assert any(
            item.evidence_id in idea.summary
            and item.quote in idea.summary
            and item.url in idea.summary
            for item in result.results
        )
        assert "not evidence that the proposed tool is needed" in idea.summary
