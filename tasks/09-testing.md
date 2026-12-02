# Task 09: Comprehensive Testing & Replayable Behavior Evaluation

- **Status:** `NOT STARTED`
- **Schedule:** Day 3–5
- **Assigned Student:** Shared (Ali & Shahzad)
- **Responsible Agent:** `qa-engineer`
- **Dependencies:** `T04`, `T05`, `T06`, `T07`, `T08`

## Objective
Build and verify the full test pyramid across unit, contract, integration, security/injection, RAG quality, model comparison, replayable agent behavior, and end-to-end user flows (U1–U10).

## Requirements
- Unit & contract tests for all modules and Pydantic/JSON schemas.
- Integration tests for M2 migrations/cache, M3 timeouts/retries/budget gate, M6i deduplication.
- Security tests: M5 allow-list/`robots.txt`/sanitizer injection, M12 input rail & claim checks.
- Behavior & eval tests: replayable agent evaluation set, M6 20+ query retrieval eval, M10 base vs. fine-tuned vs. hosted eval.
- E2E tests verifying U1–U10 (including 200h team vs. 20h solo different verdicts for same idea, Challenge, What-If v2, and `INSUFFICIENT EVIDENCE`).

## Implementation Checklist
- [ ] Organize `tests/unit/`, `tests/contract/`, `tests/integration/`, `tests/security/`, `tests/eval/`, `tests/e2e/`.
- [ ] Create prompt-injection test corpus (embedded instructions inside scraped pages).
- [ ] Create replayable agent behavior evaluation suite (golden traces/inputs).
- [ ] Execute full test suite and record results in `docs/reports/`.

## Acceptance Criteria
- 100% of unit, contract, security, and replayable eval tests pass without skipped assertions.
- All U1–U10 user journeys verified end-to-end against running services.

## Required Tests
- `pytest` across all test directories + frontend component tests.

## Expected Deliverables
- Complete `tests/` suite
- Test & evaluation summary in `docs/reports/`
