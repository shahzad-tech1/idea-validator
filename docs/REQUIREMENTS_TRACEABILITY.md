# Requirements & Traceability Matrix

**Project:** Idea Generator with Go / No-Go (CS4032 Software Construction and Development)
**Primary Source:** `Semester_Project_Description.pdf` (Pages 1–6)
**Secondary Source:** `Semester_Project_Guide.pdf` — available. All sections resolved.

> Every requirement below is extracted strictly from `Semester_Project_Description.pdf`. No unverified Guide specifications have been invented.

---

## 1. User Capabilities (U1–U10)

| ID | Capability | Acceptance Condition (from Description) | Primary Modules | Task(s) | Verification / Test |
|---|---|---|---|---|---|
| U1 | Sign up, log in, save/edit profile | Profile (skills, hours, team size, compute, goal: startup/portfolio/course project) stored, editable, changes later recommendations | M1, M2 | T03, T04, T05 | Auth + profile CRUD integration tests; UI component test; different verdict for 200h team vs 20h solo |
| U2 | Discover ideas in a niche or in general | Returns ranked list of ideas, each with a verdict and short reason | M1, M3, M6, M7, M8, M9–M11 | T04, T05, T06, T07 | Discover workflow E2E test; Discover screenshot |
| U3 | Watch agents work live | Screen shows running agent, tool calls, and spend as they happen | M1, M3, M13 | T04, T05, T12 | Streaming progress integration test; UI live trace check |
| U4 | Approve or decline expensive deep search | System states cost and waits before going over budget | M1, M3, M12, M13 | T04, T05, T06, T12 | Budget-gate pause/approve/decline state machine test |
| U5 | Submit own idea (Validate) & answer clarifying questions | Only questions that change the result are asked, then verdict card is shown | M1, M3, M6, M9–M11 | T04, T05, T06, T08 | Clarifying-question minimal-ask test; Validate E2E test |
| U6 | Read a verdict card | Shows verdict, gates, six scores with evidence links, weights, confidence, stability | M1, M11 | T05, T08 | Verdict schema validation + UI card snapshot/component test |
| U7 | Ask "what would make this GO?" | Concrete changes proposed; one can be applied giving version 2 computed by engine | M1, M2, M3, M9–M11 | T04, T05, T08 | What-if engine unit test + v2 re-run integration test |
| U8 | Press "Challenge" on a claim | Critic re-checks against evidence and defends or removes it | M1, M8, M11, M12 | T05, T06, T08 | Challenge penalty (-0.5, max -1.0; -0.1 confidence) & unsupported discard test |
| U9 | Compare ideas and see history | Past ideas and versions listed; two ideas compare on all six dimensions | M1, M2 | T03, T04, T05 | Version history API + 6-dimension comparison UI test |
| U10 | See why verdict is `INSUFFICIENT EVIDENCE` | Card states what was missing and does not guess | M1, M11, M12 | T05, T08 | Evidence gate (<3 sources or <2 platforms) & confidence (<0.5) abstention tests |

---

## 2. Module Requirements (M1–M14, M6i, M10t)

| Module | Name | Core Responsibility | Mandatory Must-Haves (Description Sec. 4) | Task(s) | Required Tests |
|---|---|---|---|---|---|
| M1 | Web UI and API Gateway | Only system entrance; chat, live progress, verdict card, approval prompt, history | Runtime-configurable API URL, login, rate limits, input validation, component tests | T04, T05, T10, T11 | Frontend component tests, API gateway validation & rate-limit tests |
| M2 | Profile, Session and Cache | Postgres (users, profiles, ideas, versions, runs); Redis (cached verdicts & retrieval) | DB migrations; cache keys include profile & rubric versions; visible cache hits; layered backend (routes, services, repositories) | T03, T04, T10, T11 | Migration check, repository/service unit tests, cache hit/invalidation tests |
| M3 | Orchestrator | Supervisor running Discover & Validate as testable state machines | Parallel agents, retries/timeouts, stop at budget & ask user, re-run only what changed, every decision traced | T06, T10, T11 | State machine transition tests, timeout/retry tests, partial re-run tests |
| M4 | Scout agents | Bring in new data from >= 3 sources (YC, HN, GitHub, Product Hunt, Reddit) | Scheduled (CronJob) & on-demand, per-source rate limits & failure handling, internet ONLY via M5 | T07, T10, T11 | Connector mock tests, rate-limit/failure handling tests, CronJob manifest check |
| M5 | Tool Layer | Single controlled exit to internet | Connectors, domain allow-list, rate limits, `robots.txt`, cache, prompt-injection sanitizer, K8s NetworkPolicy restricting egress to M5 only | T07, T10, T11 | Allow-list & `robots.txt` unit tests, sanitizer injection tests, K8s NetworkPolicy block test |
| M6 | Knowledge Base (RAG) | Searchable memory of ideas & source of every evidence item | Hybrid search + reranking; filters (date, source, niche); card IDs for citations; freshness & coverage tracking; eval on >= 20 hand-written queries | T07, T10, T11 | Hybrid retrieval eval on >= 20 queries, filter & citation integrity tests |
| M6i | Ingestion jobs | Turn fetched pages into idea cards (dedupe, chunk, embed, index) | Idempotent/repeatable without duplicates; >= 1,500 cards from >= 3 sources | T07, T10, T11 | Deduplication idempotency test; card count & source diversity check |
| M7 | Niche and Trend Analyst | Clusters cards into niches; finds rising, flat, saturated niches & gaps | Named niches, monthly time series, gap list feeding M8 & M9 | T07, T10, T11 | Clustering & time-series feature calculation unit tests |
| M8 | Idea Generator agents | Ideator, Gap Analyst, Skeptic debate to propose profile-fit ideas | Limited debate rounds (<= 3); every idea cites gap evidence; defeated ideas dropped | T06, T10, T11 | Debate round limit test, citation enforcement & Skeptic drop tests |
| M9 | Validation agents | Four parallel scorers: Demand & Pain, Competition & Differentiation, Feasibility, Risk (aligned to 6 dimensions) | Own rubric, tools, output schema each; computed features + model judgment; cites evidence IDs or abstains | T06, T08, T10, T11 | Schema validation tests, abstention on missing evidence test, parallel execution test |
| M10 | Scoring Model | Fine-tuned 1B–3B model (LoRA/QLoRA) in own container applying rubrics | >= 300 training examples (>= 60 hand-checked); fallback to hosted model; comparison of base vs fine-tuned vs hosted | T06, T08, T10, T11 | Inference contract test, hosted fallback test, benchmark comparison script |
| M10t | Fine-tuning pipeline | Offline data prep, training, evaluation, model artifact generation | Data, scripts, and documented commands in repo (no committed model weights) | T06, T08 | Reproducible script dry-run, dataset validation (>= 300 total, >= 60 human-checked) |
| M11 | Verdict Engine | Deterministic rules turning 6 scores into verdict | Plain code (NO LLM), deterministic, rules in K8s ConfigMap, unit tests for every gate, threshold edge, sensitivity, what-if | T08, T10, T11 | Exhaustive unit tests (gates, thresholds, confidence, challenge, sensitivity, what-if, worked example) |
| M12 | Critic and Guardrails | Stops unsupported claims and manipulation | Claim check vs evidence, injection defense (fetched text is data), input rail, approval above budget | T06, T08, T10, T11 | Prompt injection test suite, unsupported claim rejection test, input rail test |
| M13 | AgenticOps | Observes, limits, and evaluates agent behavior | Tracing per run, budgets, prompt & rubric registry, replayable evaluation harness, drift reports, dashboard | T09, T12, T10, T11 | Trace completeness test, replayable eval suite, drift report generation test |
| M14 | Platform | Builds, tests, ships, and runs the system | Protected `main` (+ `dev` per team Git rules), PR checks via GitHub Actions, Jenkins delivery + nightly eval, 1 Docker image/module (>= 6 distinct service images), K8s deploy with rollout & rollback | T10, T11, T13, T15 | CI workflow validation, Jenkinsfile pipeline run, K8s rollout/rollback verification |

---

## 3. Verdict Engine Rules & Cross-Cutting Non-Functional Requirements

| ID | Requirement | Specification (Description Sec. 1.3, 4, 5) | Task(s) | Verification |
|---|---|---|---|---|
| NFR-01 | Deterministic Verdict Ownership | LLM never outputs or overrides `GO` / `PIVOT` / `NO-GO` / `INSUFFICIENT EVIDENCE`; M11 owns verdict | T02, T08 | Code inspection + M11 unit tests |
| NFR-02 | Worked Example Parity | Portfolio weights (15/15/15/25/10/20) + scores (3.5/2.0/3.0/4.0/3.5/4.5) => 70.5 `GO`; -20% Feasibility weight => 69.9 `GO, BORDERLINE`; Competition 2.0->3.0 => 73.5 stable `GO` | T08 | Exact unit test matching Sec. 5.4 |
| NFR-03 | Inter-Module Contracts | JSON schemas validated via Pydantic / JSON Schema (see `docs/api/README.md` and `docs/database/README.md` — Guide Sections 2–3 fully resolved) | T02, T03, T04 | Schema contract tests in CI |
| NFR-04 | Egress & Legal Scraping | Official APIs / allowed pages only, `robots.txt` respected, rate-limited, NetworkPolicy egress restricted to M5 | T07, T11 | M5 tests + K8s NetworkPolicy test |
| NFR-05 | Security & Secrets | No committed secrets, passwords, API keys, private data, or model weights | T01–T15 | Secret scanning in GitHub Actions + `.gitignore` |
| NFR-06 | Containerization & K8s Health | One container per module (>= 6 distinct service images), liveness & readiness probes, resource requests & limits measured | T10, T11, T15 | `docker compose` build + `kubectl` pod/probe verification |
| NFR-07 | API & Schema Details | Exact endpoints and payload schemas: `docs/api/README.md`. Threshold tuning protocol: Guide Sec. 10 (build labelled set, confusion matrix, tune T_go/T_no/floor/weights). ADR/log/contribution templates: Guide Sec. 11 (applied in `docs/decisions/`, `docs/AI_USAGE_LOG.md`, `docs/CONTRIBUTIONS.md`) | T01, T03, T04, T14 | Schema contract tests in CI; tuning confusion matrix in T08 |

---

## 4. Submission Deliverables Traceability (Description Sec. 6)

| Deliverable | Requirement | Owner | Task |
|---|---|---|---|
| D1 | Public/accessible GitHub repo (`k8s/`, Dockerfiles, workflows, Jenkinsfile, fine-tuning data & scripts, rubrics, eval sets, README) | Shared (Ali lead) | T14, T15 |
| D2 | PDF Report (<= 10 pages excl. screenshots) covering architecture, verdict design + confusion matrix, KB, fine-tuning + failure case, AgenticOps, platform, limits | Shared | T14 |
| D3 | Required screenshots with one-line captions (protected main, merge-conflict PR, green/failing GH Actions & Jenkins, pods, rollout/rollback, NetworkPolicy, UI flows, trace/dashboard/drift, retrieval & fine-tuning) | Shared | T13, T14, T15 |
| D4 | AI-usage log + >= 3 short Design Decision Records (ADRs) | Shared | T14 |
| D5 | Signed Contribution Table matching `git log` history | Shared | T14, T15 |
