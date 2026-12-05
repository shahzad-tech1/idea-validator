"""Bounded public-source collection through M5 with a durable deduplicated index."""

from __future__ import annotations

import json
import re
import sqlite3
from hashlib import sha256
from pathlib import Path
from urllib.parse import urlencode

import httpx

from services.shared.schemas import IdeaCard
from services.workflow_providers import relevance_tokens, retrieval_terms, safe_text


def focused_query(idea: str) -> str:
    safe_text(idea)
    # Preserve the submitted concept words; remove conversational framing.
    terms = retrieval_terms(idea)
    return " ".join(dict.fromkeys(word for word in re.findall(r"[a-z0-9]+", idea.lower())
                                 if relevance_tokens(word) & terms))[:240] or idea[:240]


def collect(idea: str, client: httpx.Client, m5_url: str) -> tuple[list[IdeaCard], list[str]]:
    """Collect bounded public records; no request bypasses the M5 contract."""
    query = focused_query(idea)
    words = query.split()
    queries = list(dict.fromkeys([query, " ".join(words[len(words)//2:len(words)//2 + 2]),
                                 " ".join(words[-2:])]))[:3]
    hits: dict[str, tuple[str, dict]] = {}
    for focused in queries:
        url = "https://hn.algolia.com/api/v1/search?" + urlencode(
            {"query": focused, "tags": "story", "hitsPerPage": 20})
        response = client.post(m5_url.rstrip("/") + "/fetch", json={"url": url})
        response.raise_for_status()
        fetched = response.json()
        if fetched["status_code"] != 200:
            raise ValueError("Public source did not return HTTP 200")
        for hit in json.loads(fetched["body"]).get("hits", [])[:20]:
            hits[f"hackernews:{hit.get('objectID', '')}"] = ("hackernews", hit)

        stack_url = "https://api.stackexchange.com/2.3/search/advanced?" + urlencode(
            {"order": "desc", "sort": "relevance", "q": focused,
             "site": "stackoverflow", "pagesize": 20})
        response = client.post(m5_url.rstrip("/") + "/fetch", json={"url": stack_url})
        response.raise_for_status()
        fetched = response.json()
        if fetched["status_code"] != 200:
            raise ValueError("Public source did not return HTTP 200")
        for hit in json.loads(fetched["body"]).get("items", [])[:20]:
            hits[f"stackoverflow:{hit.get('question_id', '')}"] = ("stackoverflow", hit)
    cards = []
    for source, hit in hits.values():
        source_id = str(hit.get("objectID") if source == "hackernews" else hit.get("question_id"))
        if not source_id.isdigit():
            continue
        title = hit.get("title") or ""
        text = (hit.get("story_text") if source == "hackernews"
                else hit.get("body_markdown") or hit.get("excerpt")) or title
        try:
            safe_text(text)
        except ValueError:
            continue
        citation = ("https://news.ycombinator.com/item?id=" + source_id
                    if source == "hackernews" else hit.get("link", ""))
        if not citation.startswith("https://"):
            continue
        cards.append(IdeaCard(id=sha256(citation.encode()).hexdigest()[:24],
                              name=title, summary=title, problem="", customer="",
                              source=source, url=citation, text=text))
    return cards, queries


def store_cards(path: str, cards: list[IdeaCard]) -> int:
    """A SQLite primary key makes retries idempotent and commits atomic."""
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(path, timeout=10) as database:
        database.execute("CREATE TABLE IF NOT EXISTS cards (id TEXT PRIMARY KEY, body TEXT NOT NULL)")
        before = database.total_changes
        database.executemany("INSERT OR IGNORE INTO cards VALUES (?, ?)",
                             [(card.id, card.model_dump_json()) for card in cards])
        return database.total_changes - before


def indexed_cards(path: str) -> list[str]:
    """Read the committed index without creating a missing database."""
    if not path or not Path(path).is_file():
        return []
    with sqlite3.connect(Path(path).resolve().as_uri() + "?mode=ro", uri=True) as database:
        return [row[0] for row in database.execute("SELECT body FROM cards ORDER BY id LIMIT 10000")]
