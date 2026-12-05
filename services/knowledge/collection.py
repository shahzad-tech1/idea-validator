"""Bounded public-source collection through M5 with a durable deduplicated index."""

from __future__ import annotations

import json
import sqlite3
from hashlib import sha256
from pathlib import Path
from urllib.parse import urlencode

import httpx

from services.shared.schemas import IdeaCard
from services.workflow_providers import retrieval_terms, safe_text


def focused_query(idea: str) -> str:
    safe_text(idea)
    # Preserve the submitted concept words; remove conversational framing.
    terms = retrieval_terms(idea)
    return " ".join(dict.fromkeys(word for word in idea.lower().split()
                                 if word.strip(".,?!") in terms))[:240] or idea[:240]


def collect(idea: str, client: httpx.Client, m5_url: str) -> tuple[list[IdeaCard], list[str]]:
    """Collect HN stories; no direct network request bypasses the M5 contract."""
    query = focused_query(idea)
    url = "https://hn.algolia.com/api/v1/search?" + urlencode(
        {"query": query, "tags": "story", "hitsPerPage": 10})
    response = client.post(m5_url.rstrip("/") + "/fetch", json={"url": url})
    response.raise_for_status()
    fetched = response.json()
    if fetched["status_code"] != 200:
        raise ValueError("Public source did not return HTTP 200")
    cards = []
    for hit in json.loads(fetched["body"]).get("hits", [])[:10]:
        source_id = str(hit["objectID"])
        title = hit.get("title") or ""
        text = hit.get("story_text") or title
        safe_text(text)
        citation = "https://news.ycombinator.com/item?id=" + source_id
        cards.append(IdeaCard(id=sha256(citation.encode()).hexdigest()[:24],
                              name=title, summary=title, problem="", customer="",
                              source="hackernews", url=citation, text=text))
    return cards, [query]


def store_cards(path: str, cards: list[IdeaCard]) -> int:
    """A SQLite primary key makes retries idempotent and commits atomic."""
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(path, timeout=10) as database:
        database.execute("CREATE TABLE IF NOT EXISTS cards (id TEXT PRIMARY KEY, body TEXT NOT NULL)")
        before = database.total_changes
        database.executemany("INSERT OR IGNORE INTO cards VALUES (?, ?)",
                             [(card.id, card.model_dump_json()) for card in cards])
        return database.total_changes - before
