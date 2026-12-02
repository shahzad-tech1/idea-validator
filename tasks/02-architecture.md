# Task 02: System Architecture & Inter-Module Contracts

- **Status:** `NOT STARTED`
- **Schedule:** Day 1
- **Assigned Student:** Muhammad Ali (`24i-3158`)
- **Responsible Agent:** `architect`
- **Dependencies:** `T01`

## Objective
Finalize module boundaries (M1–M14), service ports/URLs, Pydantic/JSON schemas for inter-module communication, and the 3 core Design Decision Records (ADRs).

## Requirements
- Preserve M11 deterministic verdict ownership (no LLM in M11).
- Preserve M5-only internet egress architecture.
- Define strict JSON/Pydantic schemas for `StudentProfile`, `IdeaCard`, `EvidenceItem`, `DimensionScore`, `VerdictOutput`, and `AgentTraceEvent` (schemas resolved from Guide Sec. 2–3; see `docs/api/README.md` and `docs/database/README.md`).
- Define skeleton repository layout for services, `k8s/`, `docker/`, `tests/`, and `fine_tuning/`.

## Implementation Checklist
- [ ] Finalize `docs/architecture/README.md` with module boundary diagram and Discover/Validate sequence.
- [ ] Create shared Pydantic/JSON schema definitions package (`shared/schemas/` or equivalent).
- [ ] Finalize `docs/api/README.md` with exact endpoint & schema specifications.
- [ ] Review and finalize `ADR-001`, `ADR-002`, and `ADR-003` in `docs/decisions/`.

## Acceptance Criteria
- All shared schemas validate sample payloads via automated contract tests.
- Both team members agree on file/module ownership boundaries with zero conflicts.

## Required Tests
- Contract schema validation test suite (`pytest tests/contract`).

## Expected Deliverables
- `docs/architecture/README.md`
- `docs/decisions/ADR-001..003.md`
- `docs/api/README.md`
- Shared schema module with contract tests
