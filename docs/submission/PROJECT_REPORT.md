# Idea Generator with Go / No-Go — Project Report

## 1. Summary and baseline

The baseline was a contract-first multi-agent idea validator. T02–T13 add a
deterministic verdict engine, shared schemas and persistence adapters, retrieval
and ingestion controls, frontend scaffolding, AgenticOps, container/Kubernetes
configuration, and fail-closed GitHub Actions/Jenkins delivery scripts.

Local evidence is reproducible but not equivalent to hosted acceptance evidence.
The implementation remains partial in several service integrations; this report
does not convert fixtures or configuration into claims of live deployment.

## 2. Modules and architecture

M1 is the public UI/gateway; M2 stores profiles and runs; M3 orchestrates; M4
scouts and M5 is the sole internet egress boundary; M6/M6i retrieve and ingest
cards; M7–M10 analyze, generate, score, and train; M11 owns the deterministic
verdict; M12 guards prompts and evidence; M13 records traces/evaluations; M14
delivers through CI/CD and Kubernetes.

Flow: `M1 → M2/M3 → M4/M5/M6 → M7/M8/M9/M10 → M11 → M12/M13 → M1`.
The full module diagram and status table are in `docs/architecture/README.md`.
M1/M3 trace streaming and Challenge/What-If gateway proxying are partial; live
platform behavior is environment-blocked.

## 3. Verdict design and evaluation

Six dimensions are scored from 0–5: demand/pain, competition, differentiation,
feasibility, risk, and learning. M11 applies hard gates first, then weights,
confidence, and stability. The configured thresholds are `T_go=70`, `T_no=50`,
and evidence floor `1.5`; missing evidence can produce `INSUFFICIENT EVIDENCE`.
Challenge objections subtract at most 1.0 and what-if recalculates a version.

Worked example: a weighted score of 70.5 with every gate satisfied is `GO`; a
score below 50 is `NO-GO`; a score near a threshold is marked borderline when
weight or least-confident-score sensitivity changes the outcome. On four labeled
fixture cases, tuning improved accuracy from 0.75 (3/4) to 1.00 (4/4). This is
**FIXTURE-BASED**, not a statistically powered production evaluation.

## 4. Knowledge base and retrieval

The KB contract is provenance-first: cards carry source, URL, timestamps, and
deduplication keys; retrieval returns evidence IDs and citations. The local gate
ran 20 synthetic queries with recall@k 1.00 and citation rate 1.00.

The required genuine corpus of at least 1,500 cards from at least three public
sources is **PENDING EXTERNAL EVIDENCE**. The synthetic fixture generator is not
counted as that corpus, and no live-source count is claimed.

## 5. Fine-tuning

The offline M10t scaffold defines dataset preparation, hand-check flags, LoRA/
QLoRA settings, evaluation hooks, and a hosted-model fallback contract. A real
submission requires at least 300 examples, 60 independently hand-checked
examples, and a base/fine-tuned/hosted comparison including one non-improvement
case.

Those dataset, human-review, comparison, and failure-case artifacts are
**PENDING EXTERNAL EVIDENCE**. Synthetic generated rows and flags are not
represented as human review.

## 6. AgenticOps

M13 stores trace records with cost, latency, token counts, retries, cache hits,
errors, model, and rubric version. Budgets, prompt registry, replay evaluation,
drift reporting, and an aggregate dashboard are implemented locally. The replay
harness passed 2/2 fixture cases. Automatic M1/M3 trace streaming and hosted
dashboard screenshots remain partial/pending.

## 7. Platform and measurement

GitHub Actions covers Ruff, Mypy, unit/contract tests, retrieval and AgenticOps
gates, frontend checks, Compose/Kubernetes validation, and Docker/security hooks.
Jenkins has fail-closed delivery, immutable image-tag binding, rollback logic,
and nightly evaluation configuration. Kubernetes manifests define health probes,
resource requests/limits, ConfigMaps, Jobs, and M5-only egress policy.

Locally, 103 Python tests and 7 frontend tests passed; frontend lint, typecheck,
and build passed; Compose configuration parsed. Ruff currently reports 42
pre-existing errors, Mypy is blocked by hyphenated service package names, and
Docker daemon/Kubernetes cluster access was unavailable. Resource values are
initial estimates, not measured load results. Hosted runs, branch protection,
rollout/rollback, vulnerability scan, and NetworkPolicy screenshots remain
**PENDING EXTERNAL EVIDENCE**.

## 8. Known limits and next steps

The main limits are partial production service integrations, synthetic retrieval
and training fixtures, unavailable live infrastructure, missing hosted screenshots,
and pending student signatures. Next steps are to capture the required external
evidence, collect the genuine KB/training datasets, resolve Ruff/Mypy findings,
run measured Kubernetes load tests, complete gateway wiring, obtain signatures,
and merge the task branches through protected `dev` and `main`.

Traceability is maintained by the task index, ADR-001–003, AI usage log,
contribution table, and reports index. The generated PDF is an evidence-bounded
summary of this source document.
