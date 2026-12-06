"""M7 niche and trend analysis over retrieved, source-linked evidence (no LLM)."""

from __future__ import annotations

from collections import Counter
from datetime import date, timedelta
from hashlib import sha256

from services.agentic.contracts import (
    AnalyzeRequest,
    AnalyzeResponse,
    Niche,
    TrendPoint,
)
from services.agentic.cues import DISSATISFIED, GAP, PAIN
from services.shared.schemas import EvidenceItem, TrendLabel
from services.workflow_providers import niche_tokens, relevance_tokens

METHOD = "m7-term-clusters-v1"
MAX_NICHES = 5
SATURATION_MEMBERS = 6
RECENT_DAYS = 180
GENERIC = {"http", "https", "www", "com", "just", "like", "also", "using", "used", "make", "need",
           "want", "would", "could", "should", "this", "that", "they", "there", "their", "about",
           "into", "more", "than", "what", "when", "which", "will", "have", "been", "were", "your",
           "very", "much", "some", "other", "only", "even", "does", "doing", "here", "then", "them"}


def _item_date(item: EvidenceItem) -> tuple[date, bool]:
    if item.published_at is not None:
        return item.published_at, True
    return item.retrieved_at.date(), False


def _salient_terms(item: EvidenceItem, excluded: set[str]) -> set[str]:
    return {term for term in relevance_tokens(item.quote)
            if len(term) > 3 and not term.isdigit() and term not in excluded and term not in GENERIC}


def classify_trend(dates: list[date], members: int) -> TrendLabel:
    """Rising: recent half-year outnumbers the earlier record by 1.5x (and >= 2 items)."""
    if not dates:
        return TrendLabel.FLAT
    latest = max(dates)
    recent = sum(1 for value in dates if value >= latest - timedelta(days=RECENT_DAYS))
    earlier = len(dates) - recent
    if recent >= 2 and earlier > 0 and recent > 1.5 * earlier:
        return TrendLabel.RISING
    if members >= SATURATION_MEMBERS:
        return TrendLabel.SATURATED
    return TrendLabel.FLAT


def _niche(query_topic: str, terms: list[str], members: list[EvidenceItem]) -> Niche:
    dated = [_item_date(item) for item in members]
    published = sum(1 for _, is_published in dated if is_published)
    dates = [value for value, _ in dated]
    counts = Counter(value.strftime("%Y-%m") for value in dates)
    gap_items = sum(1 for item in members if GAP.search(item.quote))
    pain_items = sum(1 for item in members if PAIN.search(item.quote) or DISSATISFIED.search(item.quote))
    ids = [item.evidence_id for item in members]
    return Niche(
        niche_id="niche-" + sha256("|".join([*terms, *ids]).encode()).hexdigest()[:12],
        name=f"{query_topic}: {' / '.join(terms)}",
        terms=terms,
        evidence_ids=ids,
        monthly_counts=[TrendPoint(month=month, count=count) for month, count in sorted(counts.items())],
        trend=classify_trend(dates, len(members)),
        trend_basis=(f"publication dates of {published}/{len(members)} retrieved items"
                     if published == len(members) else
                     f"publication dates for {published} and retrieval dates for "
                     f"{len(members) - published} of {len(members)} retrieved items"),
        gap_features={
            "member_count": len(members),
            "distinct_sources": len({item.url for item in members}),
            "gap_cue_items": gap_items,
            "pain_cue_items": pain_items,
            "gap_ratio": round(gap_items / len(members), 3),
        },
    )


def analyze(request: AnalyzeRequest) -> AnalyzeResponse:
    """Cluster evidence by shared salient terms beyond the query topic.

    Clusters are disjoint: each item joins the first niche whose term it
    contains, ordered by document frequency (ties broken alphabetically).
    """
    evidence = list({item.evidence_id: item for item in request.evidence}.values())
    if not evidence:
        return AnalyzeResponse(niches=[], method=METHOD)
    topic_terms = niche_tokens(request.query)
    query_topic = " ".join(sorted(topic_terms))[:80] or request.query[:80]
    terms_by_item = {item.evidence_id: _salient_terms(item, topic_terms) for item in evidence}
    frequency = Counter(term for terms in terms_by_item.values() for term in terms)
    ranked = sorted((term for term, count in frequency.items() if count >= 2),
                    key=lambda term: (-frequency[term], term))
    assigned: set[str] = set()
    niches: list[Niche] = []
    for term in ranked:
        members = [item for item in evidence
                   if item.evidence_id not in assigned and term in terms_by_item[item.evidence_id]]
        if len(members) < 2:
            continue
        shared = Counter(t for item in members for t in terms_by_item[item.evidence_id])
        companion = next((t for t, c in sorted(shared.items(), key=lambda kv: (-kv[1], kv[0]))
                          if t != term and c == len(members)), None)
        assigned.update(item.evidence_id for item in members)
        niches.append(_niche(query_topic, [term] + ([companion] if companion else []), members))
        if len(niches) == MAX_NICHES:
            break
    remaining = [item for item in evidence if item.evidence_id not in assigned]
    if not niches and remaining:
        niches.append(_niche(query_topic, sorted(topic_terms)[:2] or ["general"], remaining))
    return AnalyzeResponse(niches=niches, method=METHOD)
