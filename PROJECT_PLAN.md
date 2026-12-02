# 48-Hour Autonomous Execution Plan

**Deadline:** 48 hours from start
**Critical Path:** `T01 -> T02 -> T03 -> T04 -> T06 -> T08 -> T10 -> T11 -> T15`
**Principle:** Claude executes all tasks end-to-end without manual gates. Establish a thin working containerized & K8s-ready deployment early; layer in remaining modules continuously.

## Phase 1 (Hours 0–8) — Foundation, Analysis, Architecture & Skeletons
- **Milestones:**
  - `T01` Project analysis & missing Guide gap resolution (Shared)
  - `T02` Architecture, module boundaries & ADR-001..003 finalized (Muhammad Ali)
  - `T03` PostgreSQL migrations, Redis cache key design & Pydantic/JSON schemas (Shahzad Ahmad)
  - Local dev environment & thin skeleton services with `/health` & `/ready` (`T04` / `T10` early setup)
- **Exit Gate:** All schemas validated, DB migrations run cleanly, skeleton services boot locally.

## Phase 2 (Hours 8–20) — Core Vertical Slice (E2E Thin Flow)
- **Milestones:**
  - `T04` Backend APIs & M1 Gateway + M2 layered services/repos (`routes -> services -> repositories`) (Muhammad Ali)
  - `T05` Frontend foundation: auth, profile editor, chat/intake, verdict card skeleton (Shahzad Ahmad)
  - `T07` Knowledge Base (M6), Tool Layer (M5), Scouts (M4), Ingestion (M6i) & Niche Analyst (M7) — begin ingesting toward `>= 1,500` cards from `>= 3` sources (Shahzad Ahmad)
  - Basic Discover/Validate thin end-to-end flow running locally
- **Exit Gate:** User can log in, save profile, trigger a basic run, and retrieve KB evidence cards.

## Phase 3 (Hours 20–32) — Multi-Agent Workflows, Fine-Tuned Scorer & Deterministic Verdict
- **Milestones:**
  - `T06` M3 Orchestrator state machines (Discover 3-round debate + Validate parallel scorers), M8, M9, M10/M10t fine-tuning (`>= 300` examples, `>= 60` hand-checked), M12 guardrails (Muhammad Ali)
  - `T08` M11 Deterministic Verdict Engine (gates, weighted score, confidence, challenge, sensitivity `BORDERLINE`, what-if v2) + threshold tuning & confusion matrix (Muhammad Ali)
  - `T09` Unit, contract, injection, and replayable behaviour evaluation tests (Shared)
- **Exit Gate:** Worked example (Sec. 5.4) passes exact unit tests; Challenge, What-If v2, and `INSUFFICIENT EVIDENCE` work end-to-end.

## Phase 4 (Hours 32–42) — Containers, Kubernetes, CI/CD & AgenticOps
- **Milestones:**
  - `T10` Dockerfiles (1 per module, `>= 6` distinct images) & `docker-compose.yml` (Shahzad Ahmad)
  - `T11` Kubernetes manifests (`k8s/`), ConfigMaps, CronJobs, `NetworkPolicy` (egress restricted to M5), measured requests/limits, rollout & rollback test (Shahzad Ahmad)
  - `T12` M13 AgenticOps: per-run tracing, budget pause/approval gate, prompt/rubric registry, replay eval harness, drift report, dashboard (Muhammad Ali)
  - `T13` GitHub Actions PR checks + Jenkinsfile delivery & nightly eval + intentional merge-conflict PR exercise (Muhammad Ali coord. / Shared)
- **Exit Gate:** All pods running in K8s; `NetworkPolicy` blocks non-M5 egress; green & failing CI/Jenkins screenshots captured.

## Phase 5 (Hours 42–48) — Full Integration, Evaluation, Documentation & Demo
- **Milestones:**
  - `T15` Full system integration, E2E test suite, bug fixing, rollout/rollback rehearsal (Shared, Ali lead)
  - `T14` Final PDF report (`<= 10` pages excl. screenshots), all required screenshots with captions, signed `CONTRIBUTIONS.md` matching `git log`, finalized `AI_USAGE_LOG.md`, `dev -> main` release PR (Shared)
- **Exit Gate:** All tasks `DONE` with evidence, `main` clean & deployable, GCR submission package complete.

---

## Student Responsibility Matrix

| Student | Owned Tasks | Owned Areas (Avoid File Conflicts) |
|---|---|---|
| **Muhammad Ali (24i-3158)** | T01 (coord), T02, T04, T06, T08, T12, T13 (coord), T15 (lead) | `docs/architecture/`, M1 API Gateway, M2 backend services, M3, M8, M9, M10/M10t, M11, M12, M13, Jenkinsfile coordination |
| **Shahzad Ahmad (24i-3090)** | T03, T05, T07, T10, T11 | M1 Frontend UI, M2 DB migrations & Redis, M4, M5, M6, M6i, M7, `docker/`, `k8s/`, infra docs |
| **Shared** | T01, T09, T13 (PR reviews & conflict), T14, T15 | Unit/integration tests, PR code reviews, eval & fine-tuning hand-checks, ADRs, `AI_USAGE_LOG.md`, `CONTRIBUTIONS.md`, PDF report |
