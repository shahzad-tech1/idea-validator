---
name: testing-and-quality
description: Test strategy covering unit, contract, injection security, RAG eval, fine-tune benchmark, replayable AgenticOps, and E2E verification.
---

# Testing and Quality Skill

## Required Test Layers
1. **Unit Tests:** M11 Verdict Engine (4 gates, `T_go`/`T_no`/`floor` boundaries, confidence `< 0.5`, challenge penalties, sensitivity +/-20% `BORDERLINE`, what-if, exact Sec. 5.4 worked example); M5 sanitizer & `robots.txt`; M7 time-series features.
2. **Contract Tests:** Pydantic/JSON Schema validation across M1->M3->M6->M9->M11->M13 boundaries.
3. **Integration Tests:** M2 Postgres migrations + Redis versioned cache hits; M3 state machine timeouts, retries, budget pause; M6i deduplication.
4. **Security & Guardrail Tests:** Prompt injection payloads in fetched pages stripped (M5) and blocked (M12); unauthorized domain rejected; unsupported claims dropped.
5. **Evaluation Suites:**
   - M6 RAG: retrieval metrics on `>= 20` hand-written queries.
   - M10/M10t: base vs. fine-tuned vs. hosted comparison + before/after M11 confusion matrix.
   - M13: replayable agent evaluation harness + drift report.
6. **Frontend & E2E:** M1 component tests + U1–U10 end-to-end flows.

## Commands
- `pytest tests/unit -q`
- `pytest tests/contract -q`
- `pytest tests/integration -q`
- `pytest tests/eval -q`
