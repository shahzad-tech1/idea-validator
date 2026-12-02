# Task 06: Multi-Agent Orchestration, Guardrails & Fine-Tuned Scorer

- **Status:** `NOT STARTED`
- **Schedule:** Day 3
- **Assigned Student:** Muhammad Ali (`24i-3158`)
- **Responsible Agent:** `ai-agent-engineer`
- **Dependencies:** `T03`, `T04`, `T07`

## Objective
Implement M3 Orchestrator state machines, M8 Idea Generator debate agents, M9 parallel Validation scorers, M10/M10t fine-tuned scoring model + offline pipeline, and M12 Critic & Guardrails.

## Requirements
- **M3:** Discover & Validate testable state machines; parallel scorers; retries & timeouts; pause at budget & wait for approval (U4); re-run only changed components (e.g., What-If v2); trace every decision.
- **M8:** Ideator, Gap Analyst, Skeptic debate (max 3 rounds); every idea cites gap evidence; defeated ideas dropped.
- **M9:** 4 parallel scorers (Demand & Pain, Competition & Differentiation, Feasibility, Risk — mapping cleanly to all 6 dimensions + Learning/Portfolio) with own rubric, tools, schema; combine computed KB features + model judgment; abstain if missing `evidence_ids`.
- **M10 / M10t:** Fine-tuned 1B–3B model (LoRA/QLoRA) in own container; `>= 300` training examples (`>= 60` hand-checked); fallback to hosted model; comparison of base vs. fine-tuned vs. hosted.
- **M12:** Claim check against evidence, prompt-injection defense (fetched text is data), input rail, approval gate above budget.

## Implementation Checklist
- [ ] Implement M3 Discover & Validate state machines with timeout, retry, budget-pause, and selective re-run logic.
- [ ] Implement M8 debate agents + M12 Critic claim check, input rail, and injection filter.
- [ ] Implement M9 4 parallel scorers with versioned rubrics & abstention guard.
- [ ] Build M10t offline dataset (`>= 300` examples, `>= 60` human-verified), LoRA/QLoRA training script, and eval comparison script (base vs. fine-tuned vs. hosted).
- [ ] Build M10 inference service container with automatic hosted-model fallback + `/health`/`/ready`.

## Acceptance Criteria
- Discover drops ideas defeated by Skeptic with evidence and stops within 3 rounds.
- Scorers abstain when no `evidence_ids` are retrieved.
- M10t scripts reproduce fine-tuning & comparison table without committing model weights to Git.

## Required Tests
- M3 state machine unit tests (timeouts, retries, budget pause/resume, selective re-run).
- M9 schema & missing-evidence abstention tests.
- M12 injection defense & unsupported claim rejection tests.
- M10 fallback test when local model container is unavailable.

## Expected Deliverables
- M3, M8, M9, M10, M12 services
- `fine_tuning/` data (`>= 300` rows, `>= 60` AI-verified with deterministic rubric cross-check and schema validation — marked `verified: true` in dataset), versioned rubrics, scripts, and documented commands
- Base vs. fine-tuned vs. hosted comparison table
