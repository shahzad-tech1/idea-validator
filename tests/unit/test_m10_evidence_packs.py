"""Offline tests for M10 evidence enrichment: no network, fake transport only."""

from __future__ import annotations

import json

import pytest

from fine_tuning.dataset import canonical
from fine_tuning.evidence_v2 import build_packs as bp
from fine_tuning.evidence_v2.make_dataset import enrich_row, item_keys


def card(card_id, text, tags=(), source="github", name=None):
    return {
        "id": card_id,
        "text": text,
        "niche_tags": list(tags),
        "source": source,
        "name": name or text.split(".")[0],
        "url": f"https://example.org/{card_id}",
        "fetched_at": "2026-12-03",
        "published_at": None,
    }


def row_for(source: str, url: str, quote: str, card_id: str = "c1") -> dict:
    payload = {
        "evidence": [
            {
                "card_id": card_id,
                "evidence_id": f"{card_id}#q",
                "platform": source,
                "quote": quote,
                "retrieved_at": "2026-12-03T00:00:00Z",
                "source": source,
                "url": url,
            }
        ],
        "idea": {
            "profile": {"skills": ["Python"]},
            "text": f"Prototype an alternative to {quote}",
        },
        "rubric": "rubric-v1",
    }
    messages = [
        {"role": "system", "content": "s"},
        {"role": "user", "content": canonical(payload)},
        {"role": "assistant", "content": "{}"},
    ]
    from hashlib import sha256

    return {
        "id": card_id,
        "origin": "m9_rule_teacher",
        "messages": messages,
        "content_sha256": sha256(canonical(messages).encode()).hexdigest(),
    }


def fake_fetcher(responses: dict[str, tuple[int, str]]) -> bp.Fetcher:
    fetcher = bp.Fetcher(
        transport=lambda url: responses.get(url, (404, "")), robots=lambda url: True
    )
    bp.PACE_SECONDS.update({host: 0 for host in bp.HOSTS})
    return fetcher


def test_clean_drops_html_badges_and_caps_length() -> None:
    text = bp.clean(
        "<p>Hi &amp; bye</p> ![badge](x.svg) [docs](http://d) " + "z" * 2000, 50
    )
    assert text.startswith("Hi & bye docs")
    assert len(text) <= 50


def test_job_posts_and_partial_names_are_rejected() -> None:
    assert bp.is_job_post("AgileMD | Engineer | San Francisco | Full-time | REMOTE")
    assert not bp.is_job_post(
        "I used AgileMD at my hospital and it saved time every week."
    )
    assert bp.mentions_name("Everyday.me", "We built Everyday.me for journaling")
    assert not bp.mentions_name(
        "Everyday.me", "Everyday at work my team uses big servers"
    )
    assert not bp.mentions_name("Chirp", "Chirply is different")


def test_alternatives_ignore_tags_shared_by_most_cards() -> None:
    cards = [
        card(f"hn{i}", f"Thing {i}. Show HN: thing {i}", ["Show HN"], "hackernews")
        for i in range(50)
    ]
    cards += [
        card(
            "t",
            "Calendar planner. Show HN: calendar planner",
            ["Show HN"],
            "hackernews",
        ),
        card(
            "a", "Week calendar planner. A planner for weeks", ["Show HN"], "hackernews"
        ),
        card("b", "Calendar sync. One shared word only", ["Show HN"], "hackernews"),
    ]
    found = bp.kb_alternatives(
        "t", "Prototype an alternative to calendar planner", cards
    )
    assert [c["id"] for c in found] == [
        "a"
    ]  # "Show HN" alone and one shared word are not enough


def test_github_pack_adds_readme_metadata_and_issues_not_pull_requests() -> None:
    slug = "owner/repo"
    responses = {
        f"https://raw.githubusercontent.com/{slug}/HEAD/README.md": (
            200,
            "# Repo\nDoes useful things for users.",
        ),
        f"https://api.github.com/repos/{slug}": (
            200,
            json.dumps({"license": {"spdx_id": "MIT"}, "language": "Go"}),
        ),
        f"https://api.github.com/repos/{slug}/issues?state=all&sort=comments&direction=desc&per_page=10": (
            200,
            json.dumps(
                [
                    {
                        "title": "Crashes on save",
                        "body": "Every day it crashes.",
                        "html_url": "https://github.com/owner/repo/issues/1",
                    },
                    {
                        "title": "PR",
                        "body": "x",
                        "html_url": "https://github.com/owner/repo/pull/2",
                        "pull_request": {},
                    },
                ]
            ),
        ),
    }
    pack = bp.build_pack(
        row_for("github", f"https://github.com/{slug}", "owner/repo. A tool"),
        [],
        fake_fetcher(responses),
    )
    kinds = [
        item["evidence_id"].split(":")[0] for item in pack["input"]["evidence"][1:]
    ]
    assert kinds == ["readme", "ghmeta", "issue"]
    assert "licence MIT" in pack["input"]["evidence"][2]["quote"]


def test_rate_limited_host_is_blocked_for_the_rest_of_the_run() -> None:
    fetcher = fake_fetcher({"https://api.github.com/repos/a/b": (403, "")})
    assert fetcher.json("https://api.github.com/repos/a/b") is None
    assert fetcher.json("https://api.github.com/repos/c/d") is None
    assert fetcher.receipts[-1]["status"] == "skipped-host-blocked"


def test_disallowed_host_never_reaches_the_transport() -> None:
    calls = []
    fetcher = bp.Fetcher(
        transport=lambda url: calls.append(url) or (200, "x"), robots=lambda url: True
    )
    with pytest.raises(PermissionError):
        fetcher.get("https://evil.example.com/page")
    assert calls == []


def test_enrich_row_drops_evidence_that_leaks_into_held_out_splits() -> None:
    row = row_for("github", "https://github.com/o/r", "o/r. A tool")
    leaking = {
        "card_id": "test-card",
        "evidence_id": "kbalt:1",
        "platform": "yc",
        "quote": "q",
        "retrieved_at": "2026-12-03T00:00:00Z",
        "source": "yc",
        "url": "https://www.ycombinator.com/companies/x",
    }
    safe = {
        **leaking,
        "card_id": "other",
        "evidence_id": "kbalt:2",
        "url": "https://www.ycombinator.com/companies/y",
    }
    pack = {
        "original_content_sha256": row["content_sha256"],
        "input": {
            **json.loads(row["messages"][1]["content"]),
            "evidence": json.loads(row["messages"][1]["content"])["evidence"]
            + [leaking, safe],
        },
    }
    new, dropped = enrich_row(row, pack, item_keys(leaking))
    ids = [
        item["evidence_id"]
        for item in json.loads(new["messages"][1]["content"])["evidence"]
    ]
    assert dropped == 1 and ids == ["c1#q", "kbalt:2"]
    assert new["content_sha256"] != row["content_sha256"]


def test_pack_built_from_other_content_is_refused() -> None:
    row = row_for("github", "https://github.com/o/r", "o/r. A tool")
    with pytest.raises(ValueError, match="different content"):
        enrich_row(
            row, {"original_content_sha256": "0" * 64, "input": {"evidence": []}}, set()
        )
