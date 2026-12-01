# Task 12: AgenticOps Observability, Budgets & Evaluation (M13)

- **Status:** `NOT STARTED`
- **Schedule:** Day 4
- **Assigned Student:** Muhammad Ali (`24i-3158`)
- **Responsible Agent:** `ai-agent-engineer`
- **Dependencies:** `T06`, `T08`

## Objective
Implement M13 AgenticOps providing per-run tracing, spend/budget enforcement, versioned prompt & rubric registry, replayable evaluation harness, drift reporting, and an operational dashboard.

## Requirements
- Per-run trace records capturing agent steps, tool calls, latency, tokens, cost (`USD`), cache hits, and `rubric_version`.
- Budget enforcement & pause/approval workflow integration (U4).
- Versioned prompt and rubric registry linked to M2 cache keys and M9/M10 scoring.
- Replayable evaluation harness verifying regressions against golden cases.
- Drift report detecting score/confidence/latency shifts across versions or time.
- Operational dashboard visualizing traces, spend, cache hits, eval pass rates, and drift.

## Implementation Checklist
- [ ] Implement M13 trace collector API & storage + live stream feed for M1 UI (U3).
- [ ] Implement versioned prompt & rubric registry.
- [ ] Implement replayable evaluation runner & drift report generator.
- [ ] Build AgenticOps dashboard view/service.
- [ ] Capture screenshots of trace, dashboard, and drift report for T14.

## Acceptance Criteria
- Every Discover/Validate run emits a complete trace with cost and rubric version.
- Exceeding budget threshold pauses execution and awaits user approval.
- Replay eval harness and drift report execute via single CLI/Jenkins command.

## Required Tests
- Trace completeness integration test, budget pause test, replay eval harness test, drift report generation test.

## Expected Deliverables
- M13 AgenticOps service & dashboard
- Prompt/rubric registry & replay eval harness
- Screenshots: trace, dashboard, drift report
