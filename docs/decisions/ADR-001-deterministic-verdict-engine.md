# ADR-001: Deterministic Verdict Engine (M11) Separate from LLM Scorers

- **Status:** Proposed (Draft — to be finalized in Task 02 / Task 08)
- **Date:** 2026-12-01
- **Owner:** Muhammad Ali (24i-3158)

## Context
LLM judges exhibit score drift, struggle with strict arithmetic thresholds, and cannot provide repeatable, auditable guarantees when evaluating student project ideas across hard constraints (hours, legal/safety blockers, evidence minimum).

## Decision
Separate scoring (M9/M10: evidence-backed 0–5 dimension scores + confidence + evidence IDs) from verdict computation (M11: plain deterministic code with no LLM calls). M11 reads weights, `T_go`, `T_no`, and `floor` from an externalized Kubernetes `ConfigMap` and runs:
1. Four hard gates (Evidence, Feasibility, Risk, Duplicate).
2. Weighted score (0–100) and confidence check (`< 0.5` -> `INSUFFICIENT EVIDENCE`).
3. Threshold classification (`GO` / `PIVOT` / `NO-GO`) + `BORDERLINE` sensitivity perturbation + minimal-change "what-would-make-GO" solver.

## Consequences
- **Positive:** 100% repeatable verdicts for identical inputs, trivial to unit-test every edge case and confusion matrix tuning iteration, zero LLM token cost for verdict/sensitivity sweeps.
- **Negative:** Requires strict schema contracts between M9/M10 and M11; rubric changes must bump rubric version in M2 Redis cache keys.
