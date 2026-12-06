# ADR-004: Discover/Validate agent stages, critic and budget/clarification pauses

- **Status:** Accepted (implementation on `feat/agent-workflow-orchestration`; live deployment not yet verified)
- **Date:** 2026-12-06

## Context

The website path called one rule-based M8 endpoint and one M9 endpoint that always
abstained, so every verdict was INSUFFICIENT EVIDENCE. M7 `/niches`, M4 and M12
`/check` were stubs, the budget-approval buttons were not wired, and `/answer` only
logged text. No free local LLM runtime is installed, and paid APIs are out of scope.

## Decision

1. **Discover (M3):** M6 retrieve → budget-gated M4 scouting when fewer than 3 usable
   items → M7 `/analyze` (disjoint term clusters, monthly series, rising/flat/saturated,
   gap features) → M8 `/ideate` (one cited candidate per niche, max 5) → up to 3 rounds
   of M8 `/review` (Gap Analyst gaps, Skeptic objections, Ideator rebuttals), each judged by
   M12 `/critique` → M3 elimination rule → scoring of at most 3 survivors.
2. **Critic (M12):** a claim is accepted only if its evidence ID was retrieved in this run,
   its excerpt is verbatim in that evidence, the source is relevant to the candidate, the
   excerpt carries a cue matching the claim kind, it is not instruction-like, and a rebuttal
   answers an accepted objection. `/check-scores` forces abstention on unresolvable citations.
3. **Elimination (M3, deterministic):** defeated when ≥2 unanswered accepted objections
   outnumber verified gaps, or when no gap is verified by round 2.
4. **Validate scoring (M9):** four lanes (`demand_pain`, `competition_differentiation`,
   `feasibility`, `risk`) called concurrently at `/score/lane/{lane}`. Each lane assesses the
   five rubric-v1 checks per dimension from cues and profile features, cites evidence per
   check, and applies `min(A, floor(5S/A + 0.5))`, abstaining below 3 assessed checks.
   Scores are labelled `rubric-v1-auto` / `automated-check-assessor-v1+cues-v1`. A configured,
   valid M10 still takes precedence; invalid M10 output falls back to the lanes.
5. **Budget gate:** M12 `/budget` denies forecasts over hard limits and pauses anything
   above the auto-approval allowance (default: any live page fetch). The gateway strips
   client-supplied approvals; `/runs/{id}/approve` resumes with approval or declines.
6. **Clarification:** Validate pauses with at most two questions when the brief names no
   target user or task; `/runs/{id}/answer` resumes with the answer appended.
7. **Contracts:** `services/agentic/contracts.py`; `WorkflowRequest.clarifications` /
   `approved_operations`; `WorkflowResult.niches` / `debate`; `RunResponse.pending` and status
   `awaiting_input`; `SearchRequest.allow_collection`; optional `EvidenceItem.published_at`
   (omitted from serialization when unknown, keeping prior payloads byte-identical).

## Consequences

- Verdicts can now be GO/PIVOT/NO-GO when evidence supports the checks; M11 remains the
  only decision-maker and is unchanged.
- Debate roles and lanes are deterministic cue/feature checks, not LLM or human judgement.
  Their output is replayable, but its validity as business judgement is unmeasured.
- Cost is reported as $0.00 because no paid provider is called; pages and processed text
  are forecast instead.
- Paused-run context lives in gateway memory; a gateway restart loses it (the user must
  start a new run).
