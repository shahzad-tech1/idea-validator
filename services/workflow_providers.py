"""Evidence adapters without seed data, network fetching, or model calls.

Source URLs are checked for syntax, not independently verified. Operators must
provide provenance-checked IdeaCard JSONL through KB_CARDS_PATH.
"""

from __future__ import annotations

import ipaddress
import json
import logging
import os
import re
from datetime import UTC, date, datetime
from hashlib import sha256
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit

from pydantic import Field

from services.agentic.debate import critic, gap_analyst, skeptic
from services.agentic.guardrails import inspect_untrusted_text
from services.knowledge.cards import Card, CardStore
from services.knowledge.retrieval import HybridRetriever
from services.shared.schemas import (
    DIMENSION_NAMES,
    Contract,
    DimensionScore,
    EvidenceItem,
    IdeaCard,
    ScoreRequest,
    ScoreResponse,
    SearchRequest,
    SearchResponse,
    StudentProfile,
)

METHOD = "evidence-scoped-rules-v1"
MODEL = "evidence-rubric-v1"
LOGGER = logging.getLogger(__name__)
STOPWORDS = {
    "a",
    "an",
    "and",
    "are",
    "as",
    "at",
    "be",
    "by",
    "for",
    "from",
    "in",
    "is",
    "it",
    "of",
    "on",
    "or",
    "the",
    "to",
    "with",
    "tool",
    "tools",
    "app",
    "build",
    "create",
}
TECHNOLOGIES = {
    "python",
    "javascript",
    "typescript",
    "react",
    "sql",
    "sqlite",
    "postgres",
    "docker",
    "api",
    "html",
    "css",
    "rust",
    "java",
    "spreadsheet",
}
INSTRUCTIONS = re.compile(
    r"(?:ignore|override|disregard).{0,40}(?:instructions|rules|rubric)|"
    r"(?:set|assign|return|output|give).{0,25}(?:score|verdict|confidence)|"
    r"<\|(?:system|assistant)|\[(?:INST|SYSTEM)\]",
    re.IGNORECASE,
)


def tokens(text: str) -> set[str]:
    return set(re.findall(r"[a-z0-9]+", text.lower())) - STOPWORDS


# Generic product vocabulary describes the format, not the niche. Keep it only
# for queries with no more specific terms, so a search for "platform" still works.
GENERIC_QUERY_TERMS = {"platform", "tool", "app", "application", "product", "service", "system", "website", "solution"}

# Prose framing and generic product terms do not describe a business niche.
QUERY_FRAMING = {"what", "which", "how", "help", "helping", "helps", "that", "their", "them", "these", "those", "using", "based", "find", "make", "web", "allow", "allows", "need", "needs", "opportunities", "exist", "idea", "users", "user"}


def _singular(token: str) -> str:
    if len(token) > 4 and token.endswith("s") and not token.endswith(("ss", "us", "is")):
        return token[:-1]
    return token


def relevance_tokens(text: str) -> set[str]:
    return {_singular(token) for token in tokens(text)}


def niche_tokens(query: str) -> set[str]:
    query_tokens = relevance_tokens(query)
    return query_tokens - GENERIC_QUERY_TERMS or query_tokens


def retrieval_terms(query: str) -> set[str]:
    """Extract topic-bearing words; retain existing short-query behavior."""
    terms = niche_tokens(query)
    return terms - QUERY_FRAMING or terms


def retrieval_relevant(query_terms: set[str], text: str) -> bool:
    """Require broad topic coverage for full briefs; fail closed on weak matches.

    This lexical guard cannot prove relevance. It avoids presenting a single
    overlapping word as support while permitting concise keyword searches.
    """
    overlap = query_terms & relevance_tokens(text)
    if len(query_terms) <= 2:
        return bool(overlap)
    return len(overlap) >= 2 and len(overlap) / len(query_terms) >= 0.5


def safe_text(text: str) -> None:
    if (
        not text.strip()
        or not inspect_untrusted_text(text).supported
        or INSTRUCTIONS.search(text)
    ):
        raise ValueError("empty, oversized, or instruction-like untrusted text")


def public_url(url: str) -> None:
    parsed = urlsplit(url)
    host = parsed.hostname or ""
    if (
        parsed.scheme not in {"https", "http"}
        or not host
        or "." not in host
        or parsed.username
        or parsed.password
        or host.endswith((".local", ".localhost", ".internal", ".invalid", ".test"))
        or host in {"example.com", "example.org", "example.net"}
        or any(character.isspace() for character in url)
    ):
        raise ValueError("evidence requires a public HTTP(S) source URL")
    try:
        address = ipaddress.ip_address(host)
    except ValueError:
        return
    if not address.is_global:
        raise ValueError("evidence URL cannot reference a private address")


def source_identity(url: str) -> str:
    """Fragments and trailing slashes do not turn one source into two."""
    parsed = urlsplit(url)
    return urlunsplit(
        (
            parsed.scheme.lower(),
            parsed.netloc.lower(),
            parsed.path.rstrip("/"),
            parsed.query,
            "",
        )
    )


def validate_evidence(items: list[EvidenceItem]) -> list[EvidenceItem]:
    if len(items) > 100:
        raise ValueError("at most 100 evidence items are supported")
    seen: set[str] = set()
    sources: set[str] = set()
    unique = []
    for item in items:
        for value in (item.evidence_id, item.card_id, item.source):
            if not value.strip() or len(value) > 500:
                raise ValueError(
                    "evidence identity and source must be non-empty and bounded"
                )
        if item.evidence_id in seen:
            raise ValueError("duplicate evidence ID")
        seen.add(item.evidence_id)
        public_url(item.url)
        safe_text(item.quote)
        identity = source_identity(item.url)
        if identity not in sources:
            sources.add(identity)
            unique.append(item)
    return unique


def search_cards(request: SearchRequest) -> SearchResponse:
    """Reuse lexical retrieval over explicit IdeaCard JSONL; cap results at 20."""
    safe_text(request.query)
    if set(request.filters) - {"source", "niche", "published_after"}:
        raise ValueError("unsupported search filters")
    if any(
        not isinstance(value, str) or not value.strip()
        for value in request.filters.values()
    ):
        raise ValueError("search filters must be non-empty strings")
    after = (
        date.fromisoformat(request.filters["published_after"])
        if "published_after" in request.filters
        else None
    )
    configured_path = os.getenv("KB_CARDS_PATH", "").strip()
    if not configured_path:
        return SearchResponse(query=request.query, results=[], total_found=0)
    path = Path(configured_path)
    if not path.exists():
        LOGGER.warning(
            "KB_CARDS_PATH file is missing; returning an empty knowledge base"
        )
        return SearchResponse(query=request.query, results=[], total_found=0)
    if path.stat().st_size > 20_000_000:
        raise OSError("KB card file exceeds 20 MB")
    store = CardStore()
    query_terms = retrieval_terms(request.query)
    seen: set[str] = set()
    try:
        with path.open(encoding="utf-8") as stream:
            # Dynamic records supplement the immutable snapshot. Scoring and
            # generation continue to receive only the same validated citations.
            from itertools import chain

            from services.knowledge.collection import indexed_cards

            dynamic = indexed_cards(os.getenv("KB_DYNAMIC_DB", ""))
            for line_number, line in enumerate(chain(stream, dynamic), 1):
                if line_number > 10_000:
                    raise ValueError("KB exceeds 10000 lines")
                if not line.strip():
                    continue
                card = IdeaCard.model_validate(json.loads(line))
                if not card.id.strip() or card.id in seen or not card.source.strip():
                    raise ValueError("invalid or duplicate card identity")
                seen.add(card.id)
                public_url(card.url)
                safe_text(card.text)
                if request.filters.get("source", card.source) != card.source:
                    continue
                if (
                    "niche" in request.filters
                    and request.filters["niche"] not in card.niche_tags
                ):
                    continue
                if after and (card.published_at is None or card.published_at < after):
                    continue
                if not os.getenv("KB_EMBEDDING_PATH") and not retrieval_relevant(query_terms, card.text):
                    continue
                store.cards[card.id] = Card(
                    card.id,
                    card.source,
                    card.id,
                    card.url,
                    "",
                    card.text,
                    card.published_at,
                    datetime.now(UTC),
                )
    except (ValueError, TypeError) as error:
        raise OSError(
            "KB card file contains invalid schema, provenance, or unsafe text"
        ) from error
    # Candidate selection and quote extraction use the same niche terms. Rank
    # against original query words that normalize to those terms.
    ranking_query = " ".join(term for term in tokens(request.query) if _singular(term) in query_terms)
    semantic = bool(os.getenv("KB_EMBEDDING_PATH"))
    if semantic:
        from services.knowledge.semantic import search as semantic_search

        hits = semantic_search(request.query, list(store.cards.values()), len(store.cards))
    else:
        hits = HybridRetriever(store).search(ranking_query, top_k=len(store.cards))
    unique_hits = []
    seen_sources: set[str] = set()
    seen_passages: set[str] = set()
    for hit in hits:
        identity = source_identity(hit.card.url)
        passage = " ".join(hit.evidence.quote.lower().split())
        if identity not in seen_sources and (not semantic or passage not in seen_passages):
            seen_sources.add(identity)
            seen_passages.add(passage)
            unique_hits.append(hit)
    results = []
    for hit in unique_hits[: min(request.top_k, 20)]:
        if semantic:
            results.append(hit.evidence)
            continue
        matches = [
            match
            for match in re.finditer(r"[a-z0-9]+", hit.card.text.lower())
            if _singular(match.group()) in query_terms
        ]
        start = max(0, matches[0].start() - 80)
        quote = hit.card.text[start : start + 280]
        digest = sha256(quote.encode()).hexdigest()[:16]
        results.append(
            EvidenceItem(
                evidence_id=f"{hit.card.card_id}#{digest}",
                card_id=hit.card.card_id,
                quote=quote,
                source=hit.card.source,
                url=hit.card.url,
                retrieved_at=hit.card.retrieved_at,
                published_at=hit.card.published_at,
            )
        )
    validate_evidence(results)
    return SearchResponse(
        query=request.query, results=results, total_found=len(unique_hits)
    )


class GenerateRequest(Contract):
    query: str = Field(min_length=1, max_length=2000)
    evidence: list[EvidenceItem] = Field(max_length=100)
    profile: StudentProfile


class GeneratedIdea(Contract):
    title: str
    summary: str
    evidence_ids: list[str] = Field(min_length=1)


class DebateExcerpt(Contract):
    evidence_id: str
    quote: str


class DebateReview(Contract):
    title: str
    gaps: list[DebateExcerpt]
    objections: list[DebateExcerpt]


class GenerateResponse(Contract):
    ideas: list[GeneratedIdea]
    method: str = METHOD
    rounds: int = 0
    reviews: list[DebateReview] = Field(default_factory=list)


def generate_ideas(request: GenerateRequest) -> GenerateResponse:
    safe_text(request.query)
    evidence = validate_evidence(request.evidence)
    ideas: list[GeneratedIdea] = []
    seen_quotes: set[str] = set()
    seen_directions: set[str] = set()
    directions = (
        (r"\b(course|lesson|learning|education|teach|student)\w*\b", "Learning resource navigator", "help learners find and organize relevant learning resources"),
        (r"\b(game|games|quiz|practice|exercise)\w*\b", "Practice activity planner", "help learners plan and revisit practice activities"),
        (r"\b(manufactur|supplier|production|hardware)\w*\b", "Supplier research workspace", "help a small team organize manufacturing and supplier research"),
        (r"\b(accessib|disabilit|screen reader)\w*\b", "Accessibility review tracker", "help teams record and follow up accessibility checks"),
        (r"\b(calendar|schedule|appointment|meeting)\w*\b", "Scheduling assistant", "help users organize scheduling choices"),
    )
    for item in evidence:
        if not niche_tokens(request.query) & relevance_tokens(item.quote) or item.quote in seen_quotes:
            continue
        seen_quotes.add(item.quote)
        matching = [entry for entry in directions if re.search(entry[0], item.quote, re.IGNORECASE)]
        direction = next((entry for entry in matching if entry[1] not in seen_directions), None)
        if direction is None:
            if matching or "Source research workspace" in seen_directions:
                continue
            title, proposal = "Source research workspace", "help users organize and compare sources in this niche"
        else:
            _, title, proposal = direction
        seen_directions.add(title)
        ideas.append(
            GeneratedIdea(
                evidence_ids=[item.evidence_id],
                title=f"{title}: {request.query[:100]}",
                summary=(
                    f"Hypothesis: prototype a tool to {proposal} for {request.query}. "
                    f"Source excerpt [{item.evidence_id}]: {item.quote} "
                    f"Source: {item.url}. This source describes an existing example, "
                    f"not evidence that the proposed tool is needed. Scope for a team of {request.profile.team_size}. "
                    "Rule-based concept proposal; user demand and delivery effort are unverified."
                ),
            )
        )
        if len(ideas) == 3:
            break
    # Gap Analyst and Skeptic surface exact source excerpts as leads, not
    # conclusions about the proposal. An M8 helper retains resolvable verbatim
    # excerpts; no independent M12 critic is called. A lexical cue cannot
    # establish that an idea has been defeated.
    reviews = []
    for idea in ideas:
        related = [item for item in evidence if niche_tokens(request.query) & relevance_tokens(item.quote)]
        gaps = critic(gap_analyst(related), evidence)
        objections = critic(skeptic(related), evidence)
        reviews.append(DebateReview(
            title=idea.title,
            gaps=[DebateExcerpt(evidence_id=source_id, quote=quote) for source_id, quote in gaps],
            objections=[DebateExcerpt(evidence_id=source_id, quote=quote) for source_id, quote in objections],
        ))
    return GenerateResponse(ideas=ideas, rounds=1 if ideas else 0, reviews=reviews)


class ScoringIdea(Contract):
    text: str = Field(min_length=1, max_length=20000)
    profile: StudentProfile | None = None


def score_evidence(request: ScoreRequest) -> ScoreResponse:
    idea = (
        ScoringIdea.model_validate(request.idea)
        if isinstance(request.idea, dict)
        else ScoringIdea(text=request.idea)
    )
    safe_text(idea.text)
    if not request.rubric.strip() or len(request.rubric) > 200:
        raise ValueError("rubric version must be non-empty and bounded")
    evidence = validate_evidence(request.evidence)
    idea_terms = niche_tokens(idea.text)
    # These are discovery cues, not rubric anchors or proof of relevance.
    # The rubric defines no numerical or confidence mapping for these cues.
    dimension_cues = {
        "demand_pain": {"problem", "pain", "manual", "slow", "costly", "difficult", "error"},
        "competition": {"alternative", "competitor", "existing", "pricing"},
        "differentiation": {"missing", "limitation", "gap", "unsupported"},
        "feasibility": {"implementation", "technical", "prototype", "development"},
        "risk": {"privacy", "security", "license", "copyright", "regulated"},
        "learning": {"learning", "education", "tutorial", "training"},
    }
    scores = []
    for dimension in DIMENSION_NAMES:
        leads = [
            item for item in evidence
            if idea_terms & relevance_tokens(item.quote)
            and dimension_cues[dimension] & relevance_tokens(item.quote)
        ]
        reason = (
            f"Abstained on {dimension}: "
            + (
                "lexical leads require human assessment; they do not establish a rubric score."
                if leads
                else "no dimension-specific evidence was identified."
            )
        )
        scores.append(
            DimensionScore(
                dimension=dimension,
                score=0,
                confidence=0,
                evidence_ids=[],
                features={"lexical_lead_count": len(leads)},
                reason=reason,
                rubric_version=request.rubric,
                model=MODEL,
            )
        )
    # The abstention convention has no decision citations. A future scorer must
    # validate every citation against supplied evidence before returning scores.
    known_ids = {item.evidence_id for item in evidence}
    if any(set(score.evidence_ids) - known_ids for score in scores):
        raise ValueError("scorer returned unknown citations")
    return ScoreResponse(scores=scores)
