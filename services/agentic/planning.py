"""M3 planning helpers: budget forecasts for expensive steps and Validate clarifying questions."""

from __future__ import annotations

import re

from services.agentic.contracts import BudgetForecast, ClarificationQuestion
from services.agentic.cues import ARTIFACT, GAP, PAIN
from services.workflow_providers import niche_tokens

# M4 collection issues up to three focused queries to two providers plus one
# supplemental provider request (see services.knowledge.collection.collect).
SCOUT_PAGES = 7
HITS_PER_PAGE = 20
CHARS_PER_HIT = 600
MIN_EVIDENCE = 3

TARGET_USER = re.compile(
    r"\b(?:for|helps?|lets?|enables?)\s+(?:\w+\s+){0,3}?(?:students?|teams?|developers?|users?|people|"
    r"teachers?|parents?|freelancers?|businesses|owners?|researchers?|patients?|creators?|managers?|"
    r"engineers?|designers?|writers?|beginners?|learners?|employees?|customers?|clubs?|families)\b",
    re.IGNORECASE,
)
JOB = re.compile(r"\b(?:track|manage|find|organi[sz]e|plan|compare|automate|learn|share|book|schedule|"
                 r"monitor|summari[sz]e|search|review|analy[sz]e|reduce|avoid|save)\w*\b", re.IGNORECASE)


def forecast_scouting(evidence_count: int) -> BudgetForecast:
    """No paid model or API is called; cost is zero by construction, pages are not."""
    return BudgetForecast(
        operation="on-demand scouting (M4 via M5)",
        steps=SCOUT_PAGES + 2,
        pages=SCOUT_PAGES,
        estimated_tokens=SCOUT_PAGES * HITS_PER_PAGE * CHARS_PER_HIT // 4,
        estimated_cost_usd=0.0,
        basis=(f"{evidence_count} usable KB items < {MIN_EVIDENCE}; up to {SCOUT_PAGES} public API pages "
               f"(Hacker News, Stack Exchange, one supplemental provider). Tokens = text processed "
               "(characters/4), not model tokens; no paid provider is configured."),
    )


def clarification_questions(idea: str) -> list[ClarificationQuestion]:
    """Ask at most two questions when the brief lacks a target user or a core job."""
    questions: list[ClarificationQuestion] = []
    if not TARGET_USER.search(idea):
        questions.append(ClarificationQuestion(
            question_id="target_user", question="Who is the target user of this idea?",
            reason="No target user was named; demand and competition checks depend on it."))
    if not (JOB.search(idea) or PAIN.search(idea) or GAP.search(idea)) or len(niche_tokens(idea)) < 3:
        questions.append(ClarificationQuestion(
            question_id="core_problem",
            question="What problem does it solve, or what task does it help them do?",
            reason="The brief is too short or names no task; retrieval needs topic-bearing words."))
    if not questions and not ARTIFACT.search(idea) and len(idea.split()) < 6:
        questions.append(ClarificationQuestion(
            question_id="format", question="What would you build (web app, bot, extension, API, ...)?",
            reason="The deliverable format is unclear."))
    return questions[:2]


def scoring_text(idea: str, clarifications: list[str]) -> str:
    extra = " ".join(answer.strip() for answer in clarifications if answer.strip())
    return f"{idea.strip()} {extra}".strip()
