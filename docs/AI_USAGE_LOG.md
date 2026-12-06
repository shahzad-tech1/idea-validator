# AI Usage Log

## 2026-12-06 overnight submission continuation

Codex read both original PDFs, audited implementation and artifacts, corrected
retrieval metric naming/provenance, added provider failure isolation and bounded
embedding work, connected workflow state telemetry, and verified a real local GPU
adapter HTTP request and website Validate run. It generated regression tests,
authentic browser captures, a Word/PDF report and requirement reconciliation.
All screenshot pixels came from actual browser/native capture attempts; the
architecture illustration is explicitly a diagram. Native terminal capture was
unavailable and was not replaced with simulated terminal output. Student
signatures, model-training human labels and required peer approval remain pending.


## 2026-12-04 workflow execution update

Codex and delegated coding agents implemented M3 HTTP execution, M6/M8/M9 evidence
adapters, terminal run results, SSE/polling UI, and regression coverage on
`feat/t15-workflow-execution`. Commits use Shahzad Ahmad's GitHub noreply identity.
The evidence rubric is explicitly provisional and causes decision abstention;
no model training, public-source collection, or human data review is claimed.

> **Requirement (Description Sec. 1.3 & Sec. 6):** Keep an AI-usage log of what AI wrote, what you changed, and why.
> **Note:** The columns follow the Guide Section 11.2 AI-usage log template.

| Date | Student | Tool / Model | Module / File(s) | What AI Generated | What Student Changed & Why |
|---|---|---|---|---|---|
| 2026-12-01 | Muhammad Ali / Shahzad Ahmad | Claude Code / Antigravity | Project Harness (`CLAUDE.md`, `.claude/`, `tasks/`, `docs/`) | Initial project harness, traceability matrix, agent/skill/rule definitions, task plan | Reviewed against both supplied PDFs; Guide requirements were reconciled in T01 |
| 2026-12-02 | Muhammad Ali | Claude Code / Sonnet 4.6 | `services/shared/schemas.py`, `services/m11_verdict/engine.py`, `services/m11_verdict/config.py`, `tests/unit/test_verdict_engine.py` | Full shared Pydantic schema package; deterministic M11 verdict engine with hard gates, confidence formula, sensitivity/BORDERLINE, what-if solver; 29-test exhaustive unit suite including Sec 5.4 worked example | Verified all 29 tests pass; confidence formula updated to count unique evidence IDs per spec |
| 2026-12-02 | Muhammad Ali / Shahzad Ahmad | Codex + delegated audit agents | T07-T11 services, tests, Docker, Compose, Kubernetes manifests | Retrieval/tool-layer controls, deterministic evaluation, security/replay tests, multi-stage images, Compose stack, Kubernetes policies/workloads, and CI validation | Rechecked each task against the guide, preserved unavailable Docker/Kubernetes evidence as limitations, and committed each task on a separate branch |
| 2026-12-03 | Muhammad Ali / Shahzad Ahmad | Codex + delegated audit agents | AgenticOps, CI/CD, and submission documentation | Trace storage, budgets, prompt registry, drift report, replay CLI, dashboard, fail-closed delivery scripts, and documentation package | Cross-checked local metrics; external screenshots, hosted runs, and signatures remain explicitly pending |
| 2026-12-06 | Muhammad Ali / Shahzad Ahmad | Claude Code / Opus 5.5 | `services/agentic/{contracts,cues,niche_analyst,debate_agents,debate_state,critic,lane_scorers,planning,execution}.py`, M4/M7/M8/M9/M12/M3 entrypoints, gateway approve/answer, `frontend/src/components/PendingAction.tsx`, tests | Discover/Validate stage orchestration, M7 analysis, M8 debate roles, M12 critic/budget gate, four M9 lanes, clarification and approval pause/resume, UI; net +27 Python and +5 frontend tests (ADR-004) | Pending student review. Local tests only (626 Python, 40 frontend); no Docker or live deployment acceptance was run. |
| 2026-12-06 | Not recorded | Codex | `ops/security/ca-rotation/` | Sanitized CA rotation runbook, approval request, and offline CA test script | No live rotation was performed; all certificate, credential, cluster, and backup details remain redacted or placeholder-only. |
| 2026-12-06 | Not recorded | Codex | `eval/retrieval/` and `tests/eval/test_retrieval_queue.py` | Candidate query template, deterministic in-process queue, human-only metrics scorer, bounded M5 provider check, and offline tests | Students must author/approve queries and provide all human labels; AI suggestions remain separate and no completed retrieval-quality claim is made. |
| 2026-12-06 | Muhammad Ali | Codex | `eval/retrieval/queries.csv`, `label_queue.csv`, `manual_label_queue.csv`, `metrics.json` | Completed lexical/semantic retrieval queue and human-only scoring workflow | Ali approved the final query set and supplied labels through the manual queue with AI recommendation fields excluded; metrics are scoped to the returned labelled pool and do not claim independent double-review agreement. |
| 2026-12-06 | Pending review | Codex | Browser acceptance and declined-run UI | Local service setup, desktop/mobile browser tests, acceptance report, and fix preserving declined status | Eight browser tests and 40 frontend unit tests passed locally; deployment, external scouting, and AgenticOps dashboard acceptance remain outstanding. |
| 2026-12-06 | Pending review | Claude Code / Opus 5.5 | `ops/security/ca-rotation/offline_ca_test.sh`, `docs/reports/CA_OFFLINE_TEST_20261206.md` | Found and fixed the Git Bash path-conversion failure in the offline CA test, ran it, and recorded the output | Offline test only with throwaway certificates; the real CA rotation is still not approved or executed. |
| 2026-12-06 | Pending review | Claude Code / Opus 5.5 | `ops/registry/`, `tests/security/test_registry_setup.py` | Prepared a registry with htpasswd login and TLS, a setup script that writes certificates and the login outside the repo, run steps, and config tests | Not started: no Docker, Minikube or Jenkins change. Only `--certs-only` was run, in a temporary folder; the login file, Docker Desktop trust and Minikube trust are unverified. |
| 2026-12-06 | Pending review | Claude Code / Opus 5.5 | `fine_tuning/evidence_v2/`, `fine_tuning/data/m10-enriched-pilot/`, `tests/unit/test_m10_evidence_packs.py` | Evidence-pack collector through the M5 ToolLayer, leakage-safe dataset writer, a 12-idea pilot and offline tests | Every pilot evidence item was read for relevance and the collector fixed for noisy matches. No labelling API was called and nothing is a label; the Groq pilot needs a student key and go-ahead. |
