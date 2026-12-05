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

from services.agentic.guardrails import inspect_untrusted_text
from services.agentic.scorers import LANE_DIMENSIONS, score_lanes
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
    seen: set[str] = set()
    try:
        with path.open(encoding="utf-8") as stream:
            for line_number, line in enumerate(stream, 1):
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
                if not tokens(request.query) & tokens(card.text):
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
    hits = HybridRetriever(store).search(request.query, top_k=len(store.cards))
    unique_hits = []
    seen_sources: set[str] = set()
    for hit in hits:
        identity = source_identity(hit.card.url)
        if identity not in seen_sources:
            seen_sources.add(identity)
            unique_hits.append(hit)
    results = []
    for hit in unique_hits[: min(request.top_k, 20)]:
        matches = [
            match
            for match in re.finditer(r"[a-z0-9]+", hit.card.text.lower())
            if match.group() in tokens(request.query)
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


class GenerateResponse(Contract):
    ideas: list[GeneratedIdea]
    method: str = METHOD


def generate_ideas(request: GenerateRequest) -> GenerateResponse:
    safe_text(request.query)
    evidence = validate_evidence(request.evidence)
    ideas: list[GeneratedIdea] = []
    seen_quotes: set[str] = set()
    for item in evidence:
        if not tokens(request.query) & tokens(item.quote) or item.quote in seen_quotes:
            continue
        seen_quotes.add(item.quote)
        ideas.append(
            GeneratedIdea(
                title=f"Scoped evidence explorer: {request.query[:100]} ({len(ideas) + 1})",
                summary=(
                    f"Prototype a single searchable reference view for {request.query}. "
                    f"Source excerpt [{item.evidence_id}]: {item.quote} "
                    f"Source: {item.url}. Limit the first version to this documented use case "
                    f"for a team of {request.profile.team_size}. "
                    "Rule-based concept proposal; user demand and delivery effort are unverified."
                ),
            )
        )
        if len(ideas) == 3:
            break
    return GenerateResponse(ideas=ideas)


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
    relevant = [item for item in evidence if tokens(idea.text) & tokens(item.quote)]
    evidence_ids = [item.evidence_id for item in relevant]
    quote_tokens = tokens(" ".join(item.quote for item in relevant))
    idea_tokens = tokens(idea.text)
    pain = len(
        quote_tokens
        & {
            "problem",
            "pain",
            "manual",
            "slow",
            "costly",
            "difficult",
            "error",
            "errors",
        }
    )
    competitors = len(
        quote_tokens
        & {
            "alternative",
            "alternatives",
            "competitor",
            "competitors",
            "existing",
            "pricing",
        }
    )
    gaps = len(
        quote_tokens & {"missing", "limitation", "limitations", "gap", "unsupported"}
    )
    risks = len(
        quote_tokens
        & {
            "privacy",
            "personal",
            "sensitive",
            "license",
            "copyright",
            "security",
            "regulated",
        }
    )
    technical = quote_tokens & idea_tokens & TECHNOLOGIES
    skills = tokens(" ".join(idea.profile.skills)) if idea.profile else set()
    matched_skills = len(technical & skills)
    unfamiliar = len(technical - skills) if idea.profile else 0
    measurements = {
        "demand_pain": (
            min(3.0, 1.0 + pain * 0.4),
            {"pain_terms": pain},
            "Pain terms are a lexical signal, not verified customer demand.",
        ),
        "competition": (
            min(2.5, 1.0 + competitors * 0.25),
            {"comparison_terms": competitors},
            "Comparison vocabulary indicates coverage; market saturation is unknown.",
        ),
        "differentiation": (
            min(2.5, 1.0 + gaps * 0.3),
            {"gap_terms": gaps},
            "Gap vocabulary does not establish that this idea is novel.",
        ),
        "feasibility": (
            min(2.5, 1.0 + matched_skills * 0.3),
            {"matched_technical_skills": matched_skills},
            "Only documented technology overlap with supplied skills is measured; effort is unknown.",
        ),
        "risk": (
            max(0.0, 1.0 - risks * 0.2),
            {"risk_terms": risks},
            "Risk terms reduce this provisional score; absence of terms establishes neither legal nor operational safety.",
        ),
        "learning": (
            min(2.5, 1.0 + unfamiliar * 0.3),
            {"unfamiliar_documented_technologies": unfamiliar},
            "Unfamiliar documented technologies suggest study topics; learning outcomes are unverified.",
        ),
    }

    def scorer(lane: str, ids: list[str], rubric: str) -> list[DimensionScore]:
        output = []
        for dimension in LANE_DIMENSIONS[lane]:
            value, features, explanation = measurements[dimension]
            output.append(
                DimensionScore(
                    dimension=dimension,
                    score=round(value, 2),
                    confidence=0.2,
                    evidence_ids=list(ids),
                    features=features,
                    reason=f"Deterministic evidence keyword heuristic. {explanation}",
                    rubric_version=rubric,
                    model=MODEL,
                )
            )
        return output

    lanes = score_lanes(idea.text, evidence_ids, request.rubric, scorer)
    scores = {score.dimension: score for lane in lanes for score in lane.scores}
    if not scores:
        scores = {
            dimension: DimensionScore(
                dimension=dimension,
                score=0,
                confidence=0,
                evidence_ids=[],
                reason="Abstained: no relevant cited evidence was supplied.",
                rubric_version=request.rubric,
                model=MODEL,
            )
            for dimension in DIMENSION_NAMES
        }
    if any(set(score.evidence_ids) - set(evidence_ids) for score in scores.values()):
        raise ValueError("scorer returned unknown citations")
    return ScoreResponse(scores=[scores[dimension] for dimension in DIMENSION_NAMES])
