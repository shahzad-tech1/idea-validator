# Requirements & Traceability Matrix

Project: Idea Generator with Go / No-Go (CS4032 Software Construction and Development)
Primary source: PDF Project.pdf (Project Description, pages 1-6)
Secondary source: PDF Project_Guide.pdf (Setup and Reference Guide, pages 1-8)
Baseline date: 2026-12-02

Both supplied PDFs were read and reconciled for T01. The description defines what must be built; the guide defines minimum formats, interfaces, setup, evaluation, and submission practices. The execution checklist is docs/PROJECT_COMPLETION_CHECKLIST.md.

## User capabilities

| ID | Requirement | Modules | Tasks | Verification |
|---|---|---|---|---|
| U1 | Sign up, log in, save/edit a profile, and let profile changes affect recommendations | M1, M2 | T03-T05 | Auth/profile integration and UI tests |
| U2 | Discover ranked ideas in a niche or generally, each with a verdict and reason | M1, M3, M6-M11 | T04-T08 | Discover E2E test and screenshot |
| U3 | Show live agents, tool calls, and spend | M1, M3, M13 | T04-T05, T12 | Streaming progress and trace checks |
| U4 | State cost and approve/decline expensive work before exceeding budget | M1, M3, M12, M13 | T04, T06, T12 | Budget pause/approval test |
| U5 | Validate a user idea, asking only result-changing clarifying questions | M1, M3, M6, M9-M11 | T04-T08 | Minimal-question and Validate E2E tests |
| U6 | Show verdict, gates, six scores with evidence, weights, confidence, and stability | M1, M11 | T05, T08 | Verdict schema and UI tests |
| U7 | Explain what would make an idea GO and apply a change as version 2 | M1-M3, M9-M11 | T04-T08 | What-if engine and v2 tests |
| U8 | Challenge claims; critic keeps only evidence-backed objections | M1, M8, M11, M12 | T05-T08 | Challenge penalty and rejection tests |
| U9 | Show history and compare two ideas on all six dimensions | M1, M2 | T03-T05 | History API and comparison UI tests |
| U10 | Explain INSUFFICIENT EVIDENCE without guessing | M1, M11, M12 | T05, T08 | Evidence and confidence abstention tests |

## Modules and mandatory requirements

| Module | Requirement | Tasks | Verification |
|---|---|---|---|
| M1 | Web UI/API gateway; only entrance; auth, rate limits, validation, live progress, verdict card | T04, T05, T10, T11 | API/component/E2E tests |
| M2 | PostgreSQL data and Redis cache; migrations; layered repositories; version-aware cache keys | T03, T04, T10, T11 | Migration, repository, cache tests |
| M3 | Discover/Validate state machines; parallel work, retries, timeouts, budgets, selective reruns, tracing | T06, T09 | State/replay tests |
| M4 | Scheduled/on-demand scouts from at least three permitted sources, exclusively through M5 | T07, T10, T11 | Source/rate-limit/CronJob tests |
| M5 | Sole internet exit; allow-list, robots.txt, rate limits, cache, sanitization | T07, T10, T11 | Security and NetworkPolicy tests |
| M6 | Hybrid BM25/vector RAG with reranking, filters, card IDs, freshness/coverage, 20-query evaluation | T07, T09 | Retrieval and citation tests |
| M6i | Repeatable ingestion; dedupe, chunk, embed, index; at least 1,500 cards from at least three sources | T07 | Idempotency/card-count tests |
| M7 | Named niches, monthly trends, classifications, and gaps for M8/M9 | T07 | Clustering/time-series tests |
| M8 | Ideator, Gap Analyst, Skeptic debate; maximum three rounds; evidence-backed ideas/objections | T06 | Debate/citation tests |
| M9 | Four lanes: Demand & Pain -> demand_pain; Competition & Differentiation -> competition and differentiation; Feasibility -> feasibility and learning; Risk -> risk | T06, T08 | Parallel/schema/abstention tests |
| M10 | Own-container 1B-3B LoRA/QLoRA model, schema validation, hosted fallback, comparison | T06, T08, T10, T11 | Inference/fallback/benchmark tests |
| M10t | Offline pipeline; at least 300 examples, 60 human checks, idea-level split | T06, T08 | Dataset/reproducibility checks |
| M11 | Deterministic code-only verdict engine; gates, score, confidence, thresholds, sensitivity, challenge, what-if | T02, T08 | Rule and worked-example tests |
| M12 | Claim/evidence checks, injection defense, input rails, approval gate | T06, T08 | Injection/unsupported-claim tests |
| M13 | Traces, budgets, version registry, replay evaluation, drift, metrics/dashboard | T09, T12 | Trace/budget/replay/drift tests |
| M14 | GitHub, Actions, Jenkins, Docker, Kubernetes, protected branches, rollout/rollback | T10, T11, T13, T15 | Pipeline/cluster evidence |

## Verdict rules

| ID | Requirement | Tasks | Verification |
|---|---|---|---|
| V1 | Six dimensions scored 0-5 with confidence and evidence IDs: demand/pain, competition, differentiation, feasibility, risk, learning/portfolio | T06, T08 | Schema/rubric tests |
| V2 | Hard gates: evidence (3 independent sources/2 platforms), feasibility, risk, duplicate | T08 | Gate matrix tests |
| V3 | Deterministic weighted score; presets sum to 100; thresholds T_go=70, T_no=50, floor=1.5 | T08 | Threshold/edge tests |
| V4 | Confidence = 0.7 times mean dimension confidence + 0.3 times min(1, sources/5); below 0.5 abstains | T08 | Formula tests |
| V5 | Verdict is GO, PIVOT, NO-GO, or INSUFFICIENT EVIDENCE; LLM never owns it | T02, T08 | Code inspection/unit tests |
| V6 | Sensitivity varies weights by plus/minus 20% and least-confident score by plus/minus 1; any flip marks BORDERLINE | T08 | Sensitivity tests |
| V7 | Accepted objections lower matching score by 0.5, maximum 1.0, and confidence by 0.1 | T08 | Challenge tests |
| V8 | What-if finds and applies a smallest change and creates a new version | T08 | Versioned integration test |
| V9 | Section 5.4 reproduces 70.5 GO, borderline sensitivity, and 73.5 stable GO | T08 | Exact worked-example test |

## Guide requirements

| ID | Requirement | Tasks | Evidence |
|---|---|---|---|
| G1 | Versioned JSON/Pydantic schemas for cards, profiles, evidence, dimension scores, verdicts, traces | T02-T04 | Schema files/contract tests |
| G2 | Required public/internal endpoints, plus /health and /ready on every service | T04, T10, T11 | API docs/probe tests |
| G3 | Repository layout, Compose development, env example, one image per deployable module | T02, T10 | Repository/Compose evidence |
| G4 | Non-root multi-stage images, pinned versions, SHA tags, dockerignore, CI scanning | T10, T13 | Docker/CI evidence |
| G5 | Official APIs/allowed pages, robots.txt, limits, cache, attribution, snapshots, no private data | T07, T11 | M5 tests/source records |
| G6 | 300 training examples, 60 human checks, idea split, LoRA/QLoRA, fallback, comparison | T06, T08 | Dataset/training artifacts |
| G7 | Traces, replay, budgets, version registry, evaluation, drift, dashboard, behavior tests | T06, T09, T12 | AgenticOps evidence |
| G8 | GitHub PR lint/types/tests/retrieval gate/Docker scan/manifest checks | T09, T13 | Action runs |
| G9 | Jenkins SHA tag/push/deploy/smoke/nightly evaluation/rollback | T13, T15 | Jenkins evidence |
| G10 | Kubernetes objects/probes/limits/ConfigMaps/Secrets/Jobs/default-deny/M5 internet/rollback | T10-T13 | Cluster/NetworkPolicy evidence |
| G11 | Tune thresholds/weights against labelled data and report confusion matrices | T08, T14 | Evaluation report |
| G12 | Three ADRs, AI log, contribution table, report, screenshots | T14, T15 | Submission package |

## T01 resolution record

## 5. Exact Guide interface inventory

### Public M1 endpoints

- POST /auth/register and POST /auth/login
- GET and PUT /profile
- POST /discover and POST /validate
- GET /runs/{id} and GET /runs/{id}/events
- POST /runs/{id}/answer and POST /runs/{id}/approve
- POST /ideas/{id}/challenge and POST /ideas/{id}/whatif
- GET /ideas, GET /ideas/{id}/versions, and GET /compare
- GET /metrics

### Internal module endpoints

- M5: POST /fetch
- M6: POST /search
- M10: POST /score
- M11: POST /verdict and POST /whatif
- M12: POST /check
- M13: POST /trace and GET /runs/{id}/trace
- Every HTTP service: GET /health and GET /ready

### Additional resolved Guide controls

- Each verdict records engine, rubric, and profile-weight versions.
- Fine-tuning data is split by idea, excludes the labelled evaluation set, covers all six dimensions and score levels, and reports MAE, within-one-point share, valid-JSON rate, real-evidence-ID share, latency, and cost.
- Behavior tests cover invalid scorer JSON, tool timeout, empty source, poisoned page, replay, and injection resistance.
- Rubrics contain anchors and a worked example for every score from 0 through 5.
- Kubernetes includes an Ingress, API autoscaling, vector-store persistence, DNS egress exceptions, measured resources from kubectl top, and M5-only public internet egress.
- Jenkins tags images by commit SHA, stops on failure, compares nightly evaluation against a stored baseline, and demonstrates rollback.
- Git history uses conventional commits and each task has one issue linked to its pull request.

- The guide is available at C:\Users\progr\Downloads\PDF Project_Guide.pdf; its requirements are no longer TBD.
- The four-scorer/six-dimension mapping is explicit in the M9 row. Learning/portfolio is a required sixth dimension, not sustainability.
- Required probe paths are /health and /ready.
- Human checking means human review; AI assistance cannot satisfy the 60-example requirement alone.
- Recorded model responses are permitted for deterministic behavior tests; acceptance E2E tests use real service contracts and persisted data.
- Existing T02 work on feat/t02-architecture-schemas is recorded as pre-existing and is not counted as T01 completion.
- GitHub Issues T01-T15 are created by WrittenByAli; branch-protection writes remain blocked because the account has write but not admin access. The exact remote state is recorded in docs/GITHUB_ISSUES_PLAN.md.

## T01 acceptance audit

- [x] Both PDFs read and reconciled.
- [x] Every U1-U10, M1-M14, verdict rule, guide requirement, task, and verification path is mapped.
- [x] No requirement depends on a missing guide.
- [x] Known blockers and out-of-sequence repository state are documented.
- [x] GitHub Issues T01-T15 created remotely by WrittenByAli.
- [x] Existing main ruleset inspected under WrittenByAli; required one-review/CI settings are still missing.
- [ ] Branch protection updated on main and configured on dev - requires repository administration.

