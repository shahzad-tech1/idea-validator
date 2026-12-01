---
name: agentic-workflows
description: State machines, 4-scorer-to-6-dimension mapping, M10 LoRA/fallback, M12 guardrails, and M13 AgenticOps tracing/budgets/eval.
---

# Agentic Workflows Skill

## M3 State Machines
- **Discover (8 steps):** `1 Intake (M1,M2)` -> `2 Niches (M7+M6)` -> `3 Ideator (M8)` -> `4 Gap Analyst (M8+M6)` -> `5 Skeptic (M8)` -> `6 Critic (M12)` *(loop steps 3–6 up to 3 rounds; drop ideas defeated with evidence)* -> `7 Validate (M9..M11)` -> `8 Result (M1,M13)`.
- **Validate (8 steps):** `1 Intake (ask clarifying Qs ONLY if verdict-changing)` -> `2 Evidence (M6, M4/M5 on-demand if approved)` -> `3 Parallel Scorers (M9+M10)` -> `4 Features (M6,M7)` -> `5 Verdict (M11)` -> `6 Challenge (M8,M12)` -> `7 Sensitivity & What-If (M11)` -> `8 Card & Trace (M1,M13)`.
- **Resilience & Cost Control:** Every step enforces timeout + bounded retries, logs cost to M13, pauses for user approval before exceeding deep-search budget (U4), and supports partial re-run (only changed components on What-If v2 or profile edit).

## M9 Four Scorers -> Six Verdict Dimensions
Run 4 scorers in parallel, each with its own versioned rubric, tools, Pydantic output schema, computed KB features + model judgment, and mandatory `evidence_ids` (abstain if missing):
1. **Demand & Pain Scorer** -> `Demand and pain`
2. **Competition & Differentiation Scorer** -> `Competition`, `Differentiation`
3. **Feasibility & Profile-Fit Scorer** -> `Feasibility for this student`, `Learning and portfolio value`
4. **Risk Scorer** -> `Risk`

## M10 / M10t Fine-Tuned Scoring Model
- Fine-tune a `1B–3B` model via LoRA/QLoRA in offline `fine_tuning/` (`>= 300` examples, `>= 60` hand-checked).
- Serve M10 in its own container; fall back automatically to configured hosted model if M10 is unreachable or times out.
- Never commit model weights; generate base vs. fine-tuned vs. hosted comparison table + failure case for report.

## M12 Guardrails & M13 AgenticOps
- **M12:** Verify every claim against `evidence_ids`, enforce input rail, block prompt injections (fetched text is untrusted data), gate over-budget runs.
- **M13:** Record `AgentTraceEvent` (`run_id`, `module`, `agent`, `tool`, `tokens`, `cost_usd`, `latency_ms`, `rubric_version`, `cache_hit`), run replayable eval suite, generate drift reports, and expose live dashboard/stream.
