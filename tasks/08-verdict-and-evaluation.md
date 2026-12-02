# Task 08: Deterministic Verdict Engine (M11) & Threshold Tuning

- **Status:** `NOT STARTED`
- **Schedule:** Day 3
- **Assigned Student:** Muhammad Ali (`24i-3158`)
- **Responsible Agent:** `backend-developer`
- **Dependencies:** `T03`, `T06`

## Objective
Implement the plain-code, deterministic M11 Verdict Engine (no LLM), externalized rule configuration (`ConfigMap`), sensitivity/`BORDERLINE` check, Challenge adjustments, What-If v2 solver, and threshold tuning with before/after confusion matrix.

## Requirements
- **Zero LLM calls** in M11; identical inputs always yield identical outputs.
- **Hard Gates (checked first):**
  1. Evidence: `>= 3` independent sources on `>= 2` platforms -> else `INSUFFICIENT EVIDENCE`
  2. Feasibility: estimated effort fits student's available hours -> else `NO-GO` (hours gap stated)
  3. Risk: no legal/safety blocker -> else `NO-GO` (blocker named)
  4. Duplicate: no existing product with same core features for same user unless `Differentiation >= 3` -> else `NO-GO` (product named)
- **Weighted Score (0–100):** `sum(weight * score) / 5` using goal presets (`Startup` 25/20/20/15/15/5, `Portfolio` 15/15/15/25/10/20, `Course project` 10/10/15/35/10/20) or justified tuned weights.
- **Confidence Gate:** `0.7 * mean(dim_confidence) + 0.3 * min(1, sources / 5) < 0.5` -> `INSUFFICIENT EVIDENCE`.
- **Thresholds:** Starting values `T_go = 70`, `T_no = 50`, `floor = 1.5` on first 5 dimensions. Tune via Guide Sec. 10 protocol: build a programmatic labelled set (clear GOs/NO-GOs/borderline/thin-evidence cases synthesised from KB data with deterministic rubric rules), run confusion matrix, adjust thresholds to improve agreement, report false-GO rate separately.
- **Challenge:** Accepted evidence-backed Skeptic objection lowers matching score by `0.5` (max `1.0`) and confidence by `0.1`.
- **Sensitivity:** Recompute with each weight `+/- 20%` (difference shared proportionally among others) and least confident score `+/- 1`; any verdict flip triggers `BORDERLINE` + flip explanation.
- **What-If ("what would make this GO?"):** Find smallest change flipping verdict; applying it triggers selective v2 re-run.

## Implementation Checklist
- [ ] Implement M11 Verdict Engine in plain Python reading rules from external YAML/`ConfigMap`.
- [ ] Implement sensitivity perturbation (`BORDERLINE`) and minimal-change What-If solver.
- [ ] Implement Challenge score/confidence adjustment pipeline with M12 Critic validation.
- [ ] Run threshold/weight tuning evaluation (Guide Sec. 10 protocol) and generate before/after confusion matrix. Keep final values in ConfigMap.
- [ ] Verify exact match with `Semester_Project_Description.pdf` Section 5.4 worked example.

## Acceptance Criteria
- Section 5.4 worked example outputs `70.5` (`GO`), `69.9` (`GO, BORDERLINE`) on -20% Feasibility weight, and `73.5` (stable `GO`) when Competition moves `2.0 -> 3.0`.
- Every gate, threshold edge, floor breach, confidence `< 0.5`, challenge cap, and what-if path passes unit tests.

## Required Tests
- Exhaustive M11 unit test suite (`pytest tests/unit/test_verdict_engine.py`).
- Before/after threshold tuning confusion matrix test/script.

## Expected Deliverables
- M11 Verdict Engine service & ConfigMap rule file
- Exhaustive unit test suite + before/after tuning confusion matrix
