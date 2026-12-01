---
name: agentic-workflows
description: Build M3 Orchestrator state machines, M8 debate loop, M9 parallel scorers, M10/M10t scoring model, M12 guardrails, and M13 AgenticOps.
---

# Agentic Workflows Skill

## State Machines (M3)
- **Discover:** Niches (M7+M6) -> Ideator (M8) -> Gap Analyst (M8+M6) -> Skeptic (M8) -> Critic (M12), max **3 rounds**; defeated ideas dropped -> Validate survivors (M9–M11).
- **Validate:** Intake (clarify only if result-changing) -> Evidence (M6/M4/M5) -> 4 Parallel Scorers (M9+M10) -> Features (M6/M7) -> Verdict (M11) -> Challenge (M8+M12) -> Stability & What-If (M11).
- Enforce per-step timeouts, retries, budget pause/approval gate (U4), and selective re-run (only changed stages on What-If v2 / profile edit).

## Scoring & Fine-Tuning (M9, M10, M10t)
- 4 parallel scorers with distinct rubrics, tools, and Pydantic output schemas; must cite `evidence_ids` or abstain.
- M10t: `>= 300` training examples (`>= 60` hand-checked), LoRA/QLoRA on 1B–3B base model; benchmark base vs. fine-tuned vs. hosted; fallback to hosted if M10 container is unavailable.

## Guardrails & AgenticOps (M12, M13)
- M12 verifies every claim against `evidence_ids`, blocks prompt injection, enforces input rail & budget gate.
- M13 records per-run traces (agent, tool, latency, tokens/cost, `rubric_version`), runs replayable evals, generates drift reports, and serves dashboard.
