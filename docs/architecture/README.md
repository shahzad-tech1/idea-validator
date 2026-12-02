# Architecture Overview

> **Status:** Baseline from `Semester_Project_Description.pdf` (Sections 3–5) and `Semester_Project_Guide.pdf` (Sections 2–3). Exact runtime/stack choices finalized in Task 02.

## 1. System Topology (M1–M14)

Every module runs in its own container on Kubernetes (minimum 6 distinct service images; target 1 container per module).

| Layer | Modules | Responsibilities |
|---|---|---|
| Edge & Gateway | **M1** Web UI + API Gateway | Sole external entry point: UI, auth, rate limits, input validation, live progress stream |
| Data & Persistence | **M2** Profile/Session/Cache (Postgres + Redis) | Users, profiles, ideas, versions, runs; versioned Redis caching (profile + rubric version keys) |
| Orchestration & Guardrails | **M3** Orchestrator, **M12** Critic & Guardrails | Discover & Validate state machines, retries/timeouts, budget approval gate, injection defense, claim check |
| Intelligence & Verdict | **M7** Niche/Trend, **M8** Idea Gen, **M9** Validation Scorers, **M10** Scoring Model, **M11** Verdict Engine | Niche clustering, 3-round debate, 4 parallel scorers + 1B–3B LoRA model, deterministic code-only Verdict Engine |
| Knowledge & Egress | **M4** Scouts, **M5** Tool Layer, **M6** KB (RAG), **M6i** Ingestion | Scheduled/on-demand scouts -> M5 (sole internet exit via K8s NetworkPolicy) -> deduplicated idea cards (>= 1,500) -> hybrid RAG |
| Offline Training | **M10t** Fine-tuning pipeline | Offline dataset prep (>= 300 examples, >= 60 hand-checked), LoRA/QLoRA training, eval vs base & hosted |
| Observability & Delivery | **M13** AgenticOps, **M14** Platform | Tracing, budgets, prompt/rubric registry, replay eval, drift reports; GitHub Actions, Jenkins, Docker, K8s |

## 2. Core Workflows

### Discover Workflow (`M1 -> M2 -> M7+M6 -> M8 -> M12 -> M9..M11 -> M13`)
1. **Request (M1, M2):** Student profile + niche wish.
2. **Niches (M7 + M6):** Identify fitting rising/flat/saturated niches and trends.
3. **Ideator (M8):** Proposes ideas citing gap evidence.
4. **Gap Analyst (M8 + M6):** Adds user complaints and missing features.
5. **Skeptic (M8):** Argues against each idea with evidence.
6. **Critic (M12):** Keeps only evidence-backed objections. *(Steps 3–6 repeat up to 3 debate rounds; ideas defeated with evidence are dropped.)*
7. **Validate (M9–M11):** Surviving ideas pass through Validate workflow.
8. **Result (M1, M13):** Ranked ideas with verdict cards + trace/cost telemetry.

### Validate Workflow (`M1 -> M3 -> M6/M4/M5 -> M9+M10 -> M6/M7 -> M11 -> M8/M12 -> M11 -> M13`)
1. **Intake (M1, M3):** Idea + profile; ask clarifying questions only if they can change the verdict.
2. **Evidence (M6, M4, M5):** Retrieve idea cards; scout on demand via M5 if budget allows.
3. **Scorers (M9 + M10):** 4 parallel scorers run with distinct rubrics, schemas, and evidence citations (abstain if missing evidence), producing all 6 verdict dimensions:
   - Scorer 1: **Demand and pain**
   - Scorer 2: **Competition** + **Differentiation**
   - Scorer 3: **Feasibility** + **Learning and portfolio value** (profile-fit: hours, skills, compute, CV/learning goals)
   - Scorer 4: **Risk** *(Learning & portfolio value is scored by Scorer 3 alongside Feasibility — both use profile skills/hours/goal as inputs per Guide Sec. 2.2)*
4. **Features (M6, M7):** Compute numeric features from KB.
5. **Verdict (M11):** Deterministic gates -> weighted score -> confidence check -> thresholds (`GO` / `PIVOT` / `NO-GO` / `INSUFFICIENT EVIDENCE`).
6. **Challenge (M8, M12):** Skeptic objects; Critic verifies against evidence (-0.5 per accepted objection, max -1.0; -0.1 confidence).
7. **Stability (M11):** +/-20% weight sensitivity & +/-1 least-confident score (`BORDERLINE` flag) + "what-would-make-GO" v2 re-run.
8. **Card (M1, M13):** Render verdict card; record trace, cost, and telemetry.

## 3. Architectural Invariants
- **Deterministic Verdict:** LLMs never decide or override `GO` / `PIVOT` / `NO-GO` / `INSUFFICIENT EVIDENCE`. M11 owns all verdict logic using rules loaded from a Kubernetes `ConfigMap`.
- **Network Isolation:** Only **M5 (Tool Layer)** may access the external internet, enforced by Kubernetes `NetworkPolicy`.
- **Untrusted External Content:** All scraped/fetched pages are treated strictly as data and sanitized in M5 + M12 before entering agent prompts.
- **Inter-Service Schemas:** Validated with Pydantic / JSON Schema (see `docs/api/README.md` and `docs/database/README.md` for all schemas from Guide Sections 2–3).
- **Health Probes:** Every service exposes `GET /health` (liveness) and `GET /ready` (readiness) on its container port.
