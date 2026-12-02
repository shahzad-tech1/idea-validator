# Testing Rules

1. **No Task `DONE` Without Evidence:** No task or module may be marked `DONE` without passing tests and recorded verification output.
2. **Verdict Engine (M11) Coverage:** Must have unit tests for:
   - All 4 hard gates (Evidence, Feasibility, Risk, Duplicate)
   - Threshold boundaries (`T_go`, `T_no`, `floor` on first 5 dimensions)
   - Confidence abstention (`< 0.5` -> `INSUFFICIENT EVIDENCE`)
   - Challenge penalty (`-0.5` per accepted objection, max `-1.0`, `-0.1` confidence) & unsupported objection discard
   - Sensitivity perturbation (`+/- 20%` weights, `+/- 1` least confident score -> `BORDERLINE`)
   - What-if v2 solver and exact Section 5.4 worked example (`70.5 GO` -> `69.9 GO, BORDERLINE` -> `73.5 stable GO`)
3. **RAG & KB (M6/M6i):** Retrieval quality must be measured on at least 20 programmatically generated evaluation queries with known expected cards; ingestion must have deduplication/idempotency tests and verify `>= 1,500` cards from `>= 3` sources.
4. **Security & Guardrails (M5/M12):** Include automated tests for prompt injection in fetched text, domain allow-list rejection, `robots.txt` respect, and unsupported claim rejection.
5. **Replayable Agent Evaluation (M13):** Agent workflows must include deterministic/replayable evaluation tests and timeout/retry/budget-pause tests (M3).
6. **Frontend & Contracts:** M1 requires component tests; inter-module contracts require schema validation tests.
7. **No Fake Passes:** Never skip assertions, weaken thresholds to pass tests, or report mocked runs as full E2E passes.
