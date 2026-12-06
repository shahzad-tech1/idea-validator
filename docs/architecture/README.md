# Architecture Overview

> **Implementation status:** Implemented locally with partial service wiring. This
> document distinguishes runnable contracts from partial workflow stubs and
> environment-blocked deployment evidence; it does not claim production readiness.

| Status | Meaning | Current examples |
|---|---|---|
| Implemented | Runnable locally and covered by tests or validation | M2 schemas/repositories, M11 verdict engine, M13 trace/evaluation primitives, M14 CI configuration |
| Partial | Contract/scaffolding exists, but a production workflow or gateway proxy is incomplete | M1/M3 trace streaming, Challenge/What-If gateway flows, M5/M9/M12 integrations; M10 remains artifact/configuration dependent |
| Environment-blocked | Configuration exists, but live evidence requires external infrastructure | Docker image build, Kubernetes rollout/rollback, NetworkPolicy enforcement, hosted CI/CD |

> **Status:** Initial baseline from `Semester_Project_Description.pdf` (Sections 3–5).
> **Guide baseline:** Sections 2–3 data formats and endpoints are defined by `PDF Project_Guide.pdf`; exact runtime/stack choices remain a T02 implementation decision.

## 0. Module-boundary diagram

```mermaid
flowchart LR
  UI[M1 UI/API Gateway] --> M2[M2 Profile/Session/Cache]
  UI --> ORCH[M3 Orchestrator]
  ORCH --> SCOUT[M4 Scouts]
  SCOUT --> TOOLS[M5 Tool Layer]
  TOOLS --> KB[M6 Knowledge Base]
  ING[M6i Ingestion] --> KB
  KB --> ANALYST[M7 Niche/Trend Analyst]
  ORCH --> IDEAS[M8 Idea Generator]
  IDEAS --> SCORERS[M9 Validation Scorers]
  SCORERS --> MODEL[M10 Scoring Model]
  SCORERS --> VERDICT[M11 Verdict Engine]
  IDEAS --> GUARD[M12 Guardrails/Critic]
  GUARD --> VERDICT
  ORCH --> OPS[M13 AgenticOps]
  MODEL --> OPS
  VERDICT --> OPS
  TOOLS -. internet only .-> NET[(Public APIs)]
  TRAIN[M10t Fine-tuning Job] -. model artifact .-> MODEL
  PLATFORM[M14 Platform] -. deploys .-> UI
```

## 0.1 Service ports and Kubernetes DNS

| Module | Local service name | Port | Boundary |
|---|---|---:|---|
| M1 | m1-gateway | 8000 | Only public HTTP entry point |
| M2 | m2-backend | 8001 | Internal |
| M3 | m3-orchestrator | 8002 | Internal |
| M4 | m4-scouts | 8003 | Internal; no direct internet |
| M5 | m5-tool-layer | 8004 | Internal; only public egress |
| M6 | m6-knowledge-base | 8005 | Internal |
| M6i | m6i-ingestion | 8006 | Internal/job endpoint |
| M7 | m7-analyst | 8007 | Internal |
| M8 | m8-idea-gen | 8008 | Internal |
| M9 | m9-scorers | 8009 | Internal |
| M10 | m10-scorer | 8010 | Internal |
| M11 | m11-verdict | 8011 | Internal |
| M12 | m12-guardrails | 8012 | Internal |
| M13 | m13-agenticops | 8013 | Internal |
| M10t/M14 | Kubernetes Job/pipeline | n/a | Offline training and delivery automation |

Services address one another by these names in Compose and by the corresponding Kubernetes Service DNS names in the cluster. Ports are configuration defaults, not hardcoded client assumptions.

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
The following describes the target architecture. The current execution uses M6,
M8 lexical excerpt selection and filtering, and M3 citation checks; it does
not call M12 or perform independent critique or multi-round debate. See
[workflow execution](../api/WORKFLOW_EXECUTION.md) for the implemented path.

1. **Request (M1, M2):** Student profile + niche wish.
2. **Niches (M7 + M6):** Identify fitting rising/flat/saturated niches and trends.
3. **Ideator (M8):** Proposes ideas citing gap evidence.
4. **Gap Analyst (M8 + M6):** Adds user complaints and missing features.
5. **Skeptic (M8):** Argues against each idea with evidence.
6. **Critic (M12):** Keeps only evidence-backed objections. *(Steps 3–6 repeat up to 3 debate rounds; ideas defeated with evidence are dropped.)*
7. **Validate (M9–M11):** Surviving ideas pass through Validate workflow.
8. **Result (M1, M13):** Ranked ideas with verdict cards + trace/cost telemetry.

### Validate Workflow (`M1 -> M3 -> M6/M4/M5 -> M10 -> M9 fallback -> M11 -> M13`)
1. **Intake (M1, M3):** Idea + profile; ask clarifying questions only if they can change the verdict.
2. **Evidence (M6, M4, M5):** Retrieve idea cards; scout on demand via M5 if budget allows.
3. **Scorers (M10 with M9 fallback):** When `M10_URL` is configured, M3 calls the structured M10 endpoint first; an unavailable or invalid M10 response is recorded and falls back to M9. Both paths enforce the shared schema and evidence-citation checks, and abstain if evidence is missing. The configured path produces all 6 verdict dimensions:
   - Scorer 1: **Demand and pain**
   - Scorer 2: **Competition** + **Differentiation**
   - Scorer 3: **Feasibility** + **Learning and portfolio value** (profile-fit: hours, skills, compute, CV/learning goals)
   - Scorer 4: **Risk**
4. **Features (M6, M7):** Compute numeric features from KB.
5. **Verdict (M11):** Deterministic gates -> weighted score -> confidence check -> thresholds (`GO` / `PIVOT` / `NO-GO` / `INSUFFICIENT EVIDENCE`).
6. **Challenge (M8, M12):** Skeptic objects; Critic verifies against evidence (-0.5 per accepted objection, max -1.0; -0.1 confidence).
7. **Stability (M11):** +/-20% weight sensitivity & +/-1 least-confident score (`BORDERLINE` flag) + "what-would-make-GO" v2 re-run.
8. **Card (M1, M13):** Render verdict card; record trace, cost, and telemetry.

## 3. Architectural Invariants
- **Deterministic Verdict:** LLMs never decide or override `GO` / `PIVOT` / `NO-GO` / `INSUFFICIENT EVIDENCE`. M11 owns all verdict logic using rules loaded from a Kubernetes `ConfigMap`.
- **Network Isolation:** Only **M5 (Tool Layer)** may access the external internet, enforced by Kubernetes `NetworkPolicy`.
- **Untrusted External Content:** All scraped/fetched pages are treated strictly as data and sanitized in M5 + M12 before entering agent prompts.
- **Inter-Service Schemas:** All modules exchange JSON validated with the versioned Pydantic/JSON schemas defined from Guide Sections 2–3.
