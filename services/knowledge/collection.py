"""Bounded public-source collection through M5 with a durable deduplicated index."""

from __future__ import annotations

import json
import re
import sqlite3
from hashlib import sha256
from pathlib import Path
from time import monotonic
from urllib.parse import quote, urlencode

import httpx

from services.shared.schemas import IdeaCard
from services.workflow_providers import relevance_tokens, retrieval_terms, safe_text

_stackexchange_backoff_until = 0.0


def focused_query(idea: str) -> str:
    safe_text(idea)
    # Preserve the submitted concept words; remove conversational framing.
    terms = retrieval_terms(idea)
    query = " ".join(dict.fromkeys(word for word in re.findall(r"[a-z0-9]+", idea.lower())
                                  if relevance_tokens(word) & terms))[:240]
    if not query:
        raise ValueError("Public collection requires searchable topic words")
    return query


def _fetch(client: httpx.Client, m5_url: str, url: str) -> dict:
    response = client.post(m5_url.rstrip("/") + "/fetch", json={"url": url})
    response.raise_for_status()
    fetched = response.json()
    if not isinstance(fetched, dict) or fetched.get("status_code") != 200:
        raise ValueError("Public source did not return HTTP 200")
    body = fetched.get("body")
    if not isinstance(body, str):
        raise ValueError("Public source body must be JSON text")
    payload = json.loads(body)
    if not isinstance(payload, dict):
        raise ValueError("Public source must return a JSON object")
    return payload


def collect(idea: str, client: httpx.Client, m5_url: str) -> tuple[list[IdeaCard], list[str]]:
    """Collect bounded public records; no request bypasses the M5 contract."""
    global _stackexchange_backoff_until

    query = focused_query(idea)
    words = query.split()
    # Keep the leading topic in shorter searches; unrelated trailing pairs can
    # otherwise pull in results that have lost the subject of the brief.
    queries = list(dict.fromkeys(focused for focused in (
        query,
        " ".join(dict.fromkeys([words[0], words[len(words)//2]])),
        " ".join(dict.fromkeys([words[0], *words[-2:]])),
    ) if focused.strip()))[:3]
    hits: dict[str, tuple[str, dict]] = {}
    unavailable: set[str] = set()
    for focused in queries:
        for source, endpoint, params, result_key, id_key in (
            ("hackernews", "https://hn.algolia.com/api/v1/search",
             {"query": focused, "tags": "story", "hitsPerPage": 20}, "hits", "objectID"),
            ("stackoverflow", "https://api.stackexchange.com/2.3/search/advanced",
             {"order": "desc", "sort": "relevance", "q": focused,
              "site": "stackoverflow", "pagesize": 20, "filter": "withbody"},
             "items", "question_id"),
        ):
            if source in unavailable:
                continue
            if source == "stackoverflow" and monotonic() < _stackexchange_backoff_until:
                continue
            try:
                payload = _fetch(client, m5_url, endpoint + "?" + urlencode(params))
                if source == "stackoverflow":
                    backoff = payload.get("backoff", 0)
                    if isinstance(backoff, (int, float)) and backoff > 0:
                        # Do not sleep in ingestion; defer this method across calls too.
                        _stackexchange_backoff_until = max(
                            _stackexchange_backoff_until, monotonic() + backoff)
                        unavailable.add(source)
                    if payload.get("quota_remaining") == 0:
                        unavailable.add(source)
                    if any(key in payload for key in ("error_id", "error_name", "error_message")):
                        unavailable.add(source)
                        continue
                rows = payload.get(result_key)
                if not isinstance(rows, list):
                    raise ValueError("Public source results must be a list")
                for hit in rows[:20]:
                    if isinstance(hit, dict):
                        hits[f"{source}:{hit.get(id_key, '')}"] = (source, hit)
            except (httpx.HTTPError, ValueError):
                # One attempt at a failing provider per collection; retain earlier hits.
                unavailable.add(source)
    cards = []
    for source, hit in hits.values():
        source_id = str(hit.get("objectID") if source == "hackernews" else hit.get("question_id"))
        if not re.fullmatch(r"[1-9][0-9]*", source_id):
            continue
        title = hit.get("title") or ""
        if not isinstance(title, str):
            continue
        text = (hit.get("story_text") if source == "hackernews"
                else hit.get("body_markdown") or hit.get("body") or hit.get("excerpt")) or title
        if not isinstance(text, str):
            continue
        try:
            safe_text(text)
        except ValueError:
            continue
        citation = ("https://news.ycombinator.com/item?id=" + source_id
                    if source == "hackernews" else "https://stackoverflow.com/questions/" + source_id)
        cards.append(IdeaCard(id=sha256(citation.encode()).hexdigest()[:24],
                              name=title, summary=title, problem="", customer="",
                              source=source, url=citation, text=text))
    topic = relevance_tokens(idea)
    software = bool(topic & {"software", "code", "api", "password", "app", "web", "developer", "hosted"})
    providers = ("github", "crossref") if software else ("crossref",)
    for provider in providers:
        try:
            supplemental = collect_provider(provider, query, client, m5_url)
        except (httpx.HTTPError, ValueError):
            continue
        if supplemental:
            cards.extend(supplemental)
            break
    return cards, queries


def collect_provider(provider: str, query: str, client: httpx.Client, m5_url: str) -> list[IdeaCard]:
    """Fetch at most ten public repository or research records through M5."""
    safe_text(query)
    if provider == "github":
        url = "https://api.github.com/search/repositories?" + urlencode({"q": query, "per_page": 10})
        rows = _fetch(client, m5_url, url).get("items")
    elif provider == "crossref":
        url = "https://api.crossref.org/works?" + urlencode({
            "query.bibliographic": query, "rows": 10, "select": "DOI,title,abstract,URL"})
        message = _fetch(client, m5_url, url).get("message")
        if not isinstance(message, dict):
            raise ValueError("Crossref message must be an object")
        rows = message.get("items")
    else:
        raise ValueError("Unsupported public provider")
    if not isinstance(rows, list):
        raise ValueError("Public source results must be a list")
    cards: dict[str, IdeaCard] = {}
    for row in rows[:10]:
        if not isinstance(row, dict):
            continue
        if provider == "github":
            title = row.get("full_name")
            if not isinstance(title, str) or not re.fullmatch(
                r"[a-zA-Z0-9][a-zA-Z0-9-]{0,38}/[a-zA-Z0-9_.-]+", title
            ) or title.rsplit("/", 1)[-1] in {".", ".."}:
                continue
            # Repository identity is case-insensitive; never trust html_url.
            citation = "https://github.com/" + title.lower()
            text = row.get("description") or ""
        else:
            doi = row.get("DOI")
            titles = row.get("title")
            if not isinstance(doi, str) or not re.fullmatch(r"10\.[0-9]{4,9}/[^\s]+", doi):
                continue
            if not isinstance(titles, list) or not all(isinstance(item, str) for item in titles):
                continue
            title = " ".join(titles)
            citation = "https://doi.org/" + quote(doi.lower(), safe="/")
            text = row.get("abstract") or title
        if not isinstance(text, str):
            continue
        try:
            safe_text(text)
        except ValueError:
            continue
        card_id = sha256(citation.encode()).hexdigest()[:24]
        cards[card_id] = IdeaCard(id=card_id, name=title, summary=title, problem="", customer="",
                                  source=provider, url=citation, text=text)
    return list(cards.values())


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
