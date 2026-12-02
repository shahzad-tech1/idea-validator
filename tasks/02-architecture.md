# Task 02: System Architecture & Inter-Module Contracts

- **Status:** `COMPLETE — verified locally; remote PR review still required`
- **Schedule:** Day 1
- **Assigned Student:** Muhammad Ali (`24i-3158`)
- **Responsible Agent:** `architect`
- **Dependencies:** `T01`

## Objective
Finalize module boundaries (M1–M14), service ports/URLs, Pydantic/JSON schemas for inter-module communication, and the 3 core Design Decision Records (ADRs).

## Requirements
- Preserve M11 deterministic verdict ownership (no LLM in M11).
- Preserve M5-only internet egress architecture.
- Define strict JSON/Pydantic schemas for `StudentProfile`, `IdeaCard`, `EvidenceItem`, `DimensionScore`, `VerdictInput`/`VerdictOutput`, and `AgentTraceEvent` according to Guide Sections 2-3.
- Define skeleton repository layout for services, `k8s/`, `docker/`, `tests/`, and `fine_tuning/`.

## Implementation Checklist
- [x] Finalize `docs/architecture/README.md` with module boundary diagram, ports, and Discover/Validate sequence.
- [x] Create shared Pydantic/JSON schema definitions package (`services/shared/schemas.py`).
- [x] Finalize `docs/api/README.md` with exact endpoint and schema specifications.
- [x] Review and finalize ADR-001, ADR-002, and ADR-003 in `docs/decisions/`.

## Acceptance Criteria
- All shared schemas validate sample payloads via automated contract tests.
- Both team members agree on file/module ownership boundaries with zero conflicts; the ownership decision is recorded in the T02 issue/PR review.

## Required Tests
- Contract schema validation test suite (`pytest tests/contract`) — 7 tests passing.

## Expected Deliverables
- `docs/architecture/README.md`
- `docs/decisions/ADR-001..003.md`
- `docs/api/README.md`
- Shared schema module with contract tests
- `config/verdict_rules.yaml`
- `docker/`, `k8s/`, `jobs/`, `fine_tuning/`, `rubrics/`, `config/`, and `eval/` skeleton directories
