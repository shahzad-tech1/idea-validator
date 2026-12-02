# Project Completion Checklist — Idea Generator with Go/No-Go

This is the canonical execution checklist. The project description defines what must be built; the project guide defines the required formats, interfaces, and operational practices. This checklist reconciles both documents.

## Reconciliation rules

- The PDFs are the authoritative source for project requirements.
- This checklist adds execution sequencing, branch names, review gates, and evidence expectations.
- M1–M14 are the required project modules. M14 is the platform/delivery layer, not an additional application service; therefore application skeletons are M1–M13.
- The six verdict dimensions are: demand and pain, competition, differentiation, feasibility, risk, and learning/portfolio value. There is no seventh “sustainability” dimension.
- The four validation scorer lanes are: demand/pain; competition/differentiation; feasibility for the student; and risk. Learning/portfolio value must still be produced and scored under its own versioned rubric, with its ownership and computation documented clearly.
- The guide requires at least 60 examples checked by humans. AI-assisted drafting or verification does not replace human checking.
- Recorded model responses may be replayed in deterministic behavior tests, as explicitly permitted by the guide. End-to-end acceptance tests must still exercise real service contracts and real persisted data.
- The guide requires `/health` and `/ready` on every service; `/healthz` and `/readyz` are not substitutes.
- The database checklist covers the complete entity set from Guide Figure 1: users, profiles, ideas, idea_versions, verdicts, dimension_scores, approvals, traces_index, conversations, cards, card_sources, niches, niche_stats, and ingestion_runs.

## Infrastructure and setup

- [ ] Create or reconcile the project harness (`CLAUDE.md`, agents, skills, rules, tasks, and docs).
- [ ] Resolve every documented TBD against the PDFs and record decisions.
- [ ] Create the development branch from `main` and push it only when implementation begins.
- [ ] Open the T02 implementation pull request for shared schemas, M1–M13 service skeletons, and the M11 engine when those changes are ready; link it to the T02 issue and obtain the second-student review. The PR number is assigned by GitHub and is not fixed.
- [ ] Obtain the required second-student review before merging PR #3.

## T01 — Project analysis

- [ ] PDFs ingested and all TBDs resolved.
- [ ] Requirements traceability matrix complete (`docs/REQUIREMENTS_TRACEABILITY.md`).
- [ ] GitHub Issues created for T01–T15, exactly one issue per task, with owner, dependencies, acceptance criteria, evidence, and linked pull request.
- [ ] Branch protection configured on `main` and `dev`.

## T02 — Architecture and shared schemas

- [x] Six Pydantic inter-module contract groups are defined and validated.
- [x] Reusable service factory and `/health` plus `/ready` probes are implemented.
- [ ] M1–M13 service skeletons expose the required probes.
- [x] `services/m11_verdict/engine.py` contains the deterministic, zero-LLM verdict engine.
- [x] Verdict configuration is externalized through YAML/ConfigMap-compatible configuration.
- [x] M11 unit tests pass, including gates, thresholds, confidence, sensitivity, and what-if behavior.
- [x] At least three ADRs follow Guide Section 11.1.
- [x] Architecture diagram is current.

## T03 — Database and migrations

- [ ] PostgreSQL migrations cover all 14 entities listed in Guide Figure 1.
- [ ] `pgvector` and the vector column are configured for knowledge-base retrieval.
- [ ] Redis cache keys include the idea, profile version, and rubric/engine versions; for example `verdict:{idea_hash}:profile_v{pv}:rubric_v{rv}`.
- [ ] SQLAlchemy repository layers are separated from routes and services.
- [ ] Migration smoke test proves `alembic upgrade head` creates the complete schema.

## T04 — Backend API (M1 gateway and M2 backend)

- [ ] Authentication, profile, discover, validate, approval, answer, idea, challenge, what-if, history, comparison, and metrics routes are implemented.
- [ ] Discover progress uses SSE or WebSocket as documented.
- [ ] Routes use the layered `routes → services → repositories` design.
- [ ] All request and response bodies are schema-validated.
- [ ] Authentication, profile, and discover-flow integration tests pass.

## T05 — Frontend (M1 UI)

- [ ] Sign-up and login pages.
- [ ] Profile form for skills, hours, weeks, team size, compute, and goal.
- [ ] Discover UI with live agent progress.
- [ ] Validate flow with clarifying questions and verdict card.
- [ ] Verdict card shows verdict, gates, six dimensions, evidence, confidence, and stability.
- [ ] Challenge, what-if version 2, budget approval, history, and comparison views.
- [ ] Runtime API URL comes from configuration; no hardcoded `localhost`.
- [ ] Component tests pass.

## T06 — Agents and AI (M3, M8, M9, M10, M10t, M12)

- [ ] M3 implements Discover and Validate state machines with timeouts, retries, budgets, approvals, selective reruns, and tracing.
- [ ] M8 implements Ideator → Gap Analyst → Skeptic debate, limited to three rounds, with evidence citations.
- [ ] M9 implements the four documented scorer lanes and emits all six required dimension scores through explicit, documented ownership.
- [ ] Scorers use versioned rubrics, computed features, evidence IDs, and abstain when required evidence is missing.
- [ ] M12 validates claims, strips prompt injection from fetched data, applies input rails, and gates expensive work.
- [ ] M10t contains at least 300 training examples, at least 60 human-checked examples, idea-level splitting, LoRA/QLoRA training, and base/fine-tuned/hosted comparison.
- [ ] M10 serves the model in its own container with schema validation and hosted-model fallback.
- [ ] Tests cover timeouts, retries, budget pause/resume, selective reruns, missing evidence, injection defense, unsupported claims, and model fallback.

## T07 — Tool layer, scouts, knowledge base, ingestion, and analyst

- [ ] M5 enforces domain allow-listing, per-domain limits, robots.txt, caching, sanitization, and `POST /fetch`.
- [ ] M4 collects from at least three permitted sources exclusively through M5.
- [ ] M6i is idempotent, deduplicates by content hash, chunks, embeds, and indexes.
- [ ] The knowledge base contains at least 1,500 cards from at least three sources.
- [ ] M6 provides hybrid BM25/vector retrieval, reranking, filters, freshness, coverage, and source-linked evidence IDs.
- [ ] M7 produces named niches, monthly trend series, rising/flat/saturated classifications, and gap features for M8/M9.
- [ ] Tool-layer security, ingestion, clustering, and retrieval tests pass.
- [ ] Retrieval quality is measured on at least 20 hand-written queries.

## T08 — Verdict completion and tuning

- [ ] M11 reads its rules from the Kubernetes-compatible configuration.
- [ ] Threshold and weight tuning includes before/after confusion matrices.
- [ ] Guide Section 5.4 reproduces 70.5 GO, the borderline sensitivity result, and the 73.5 stable GO what-if result.
- [ ] M11 is wired into M3.
- [ ] Challenge handling applies only critic-accepted objections and follows the documented score/confidence reductions.

## T09 — Testing suite

- [ ] Contract round-trip tests cover all inter-module payloads.
- [ ] M5 security tests cover allow-list rejection, robots.txt, rate limiting, and injection stripping.
- [ ] M6 retrieval evaluation records precision/recall for at least 20 queries.
- [ ] M11 unit tests run in CI.
- [ ] M3 replayable evaluations cover deterministic replay, timeout, and budget pause.
- [ ] Frontend component tests pass.
- [ ] E2E test covers register → profile → discover → validate → verdict card using real persisted data.

## T10 — Docker and Compose

- [ ] Each deployable application module has a multi-stage Dockerfile; at least six distinct images are built.
- [ ] Images use non-root users, pinned versions, slim bases, and no secrets or model weights baked in.
- [ ] HTTP services expose health checks for `/health`.
- [ ] Compose includes Postgres, Redis, and the application services.
- [ ] Frontend API URL is configured at runtime.
- [ ] Compose builds cleanly and all services become healthy.
- [ ] Core U1–U6 flow works against Compose.

## T11 — Kubernetes

- [ ] Namespace, ConfigMaps, example Secrets, Postgres/Redis storage, services, deployments, and scheduled jobs are defined.
- [ ] Every workload has `/health` liveness, `/ready` readiness, measured requests/limits, and pinned non-root images.
- [ ] Default egress is denied; only M5 can reach the public internet, with required service-to-service and DNS exceptions.
- [ ] Client-side manifest validation passes.
- [ ] All pods reach Running and Ready.
- [ ] NetworkPolicy behavior is demonstrated for M5 and a non-M5 workload.
- [ ] Rolling update and `kubectl rollout undo` are demonstrated.
- [ ] Resource measurements are documented.

## T12 — AgenticOps (M13)

- [ ] Trace events are persisted and retrievable by run ID.
- [ ] Per-run cost, latency, cache, fallback, approval, and verdict metrics are available.
- [ ] Token, page, step, and cost budgets are enforced.
- [ ] Replayable nightly evaluation uses deterministic seeds or recorded responses.
- [ ] Drift reporting covers freshness, niche coverage, and verdict distribution.
- [ ] Timeout, retry, and budget-pause tests pass.

## T13 — CI/CD

- [ ] GitHub Actions runs lint, type checks, tests, retrieval quality checks, Docker builds/scans, and manifest validation on every PR.
- [ ] Required checks protect `main` and `dev` as applicable.
- [ ] Jenkins builds and tags by commit SHA, tests, pushes, deploys, smoke-tests, and runs nightly evaluation.
- [ ] Failed pipelines stop without promotion.
- [ ] The intentional merge-conflict exercise is completed and retained as evidence.

## T14 — Documentation and submission evidence

- [ ] AI-usage log is complete using Guide Section 11.2.
- [ ] Contributions document matches Git history and is signed by both students.
- [ ] Three or more ADRs use Guide Section 11.1.
- [ ] API, database, deployment, and report documentation match the implementation.
- [ ] Final report is at most 10 pages excluding screenshots and covers all required topics.
- [ ] Required screenshots are captured with one-line captions.

## T15 — Final integration and release

- [ ] Full E2E flow passes: register → profile → Discover → Validate → verdict → Challenge → What-if → Compare.
- [ ] All CI checks are green on `dev`.
- [ ] Release PR from `dev` to `main` is reviewed and approved by both students.
- [ ] Release is merged and tagged `v1.0.0`.
- [ ] The repository, report, screenshots, AI-usage log, ADRs, and signed contribution table are ready for submission.

