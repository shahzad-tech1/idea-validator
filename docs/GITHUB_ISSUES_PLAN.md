# GitHub Issues Plan

Repository: shahzad-tech1/idea-validator
Required identity: writtenByali
Status: local plan prepared; remote creation is blocked because the connected account is Abdullah-SE-bit with read-only access.

Create exactly one issue per task, using title format T## — <task name>. Each issue body must include owner, scope, dependencies, acceptance criteria, required evidence, and the linked pull request once opened. Use labels task and the relevant area.

| Issue | Title | Owner | Dependencies | Acceptance focus |
|---|---|---|---|---|
| T01 | Project analysis and guide reconciliation | Muhammad Ali accountable; Shahzad reviewer | None | Reconciled source register, resolved-TBD register, complete traceability, issue plan, branch-protection evidence |
| T02 | Architecture and shared schemas | Muhammad Ali | T01 | Module boundaries, contracts, probes, ADRs, deterministic M11 baseline |
| T03 | Database and migrations | Shahzad Ahmad | T02 | Complete migrations, vector support, repositories, migration smoke test |
| T04 | Backend API | Muhammad Ali | T02, T03 | Auth/profile/discover/validate/idea routes, SSE, metrics, integration tests |
| T05 | Frontend UI | Shahzad Ahmad | T02, T04 | Auth/profile, Discover/Validate, verdict, challenge, what-if, history/comparison |
| T06 | Agents and AI | Muhammad Ali | T03, T04, T07 | Orchestrator, ideation, four scorer lanes, model pipeline, guardrails |
| T07 | Tool layer and knowledge base | Shahzad Ahmad | T03 | M4/M5/M6/M6i/M7, three sources, 1,500 cards, retrieval benchmark |
| T08 | Verdict completion and tuning | Muhammad Ali | T03, T06 | M11 rules, worked example, tuning matrices, challenge and what-if |
| T09 | Testing suite | Shared | T04-T08 | Contract, security, retrieval, replay, component, and E2E tests |
| T10 | Docker and Compose | Shahzad Ahmad | T02, T04-T08 | Multi-stage images, non-root, Compose health and core flow |
| T11 | Kubernetes | Shahzad Ahmad | T10 | Deployments, storage, probes, limits, NetworkPolicy, rollout/rollback |
| T12 | AgenticOps | Muhammad Ali | T06, T08 | Traces, budgets, metrics, replay, drift, dashboard |
| T13 | CI/CD | Muhammad Ali coordinating; Shared review | T10, T11 | Actions, Jenkins, SHA images, smoke/nightly evaluation, conflict evidence |
| T14 | Documentation and submission | Shared | T09-T13 | Report, screenshots, ADRs, AI log, signed contributions |
| T15 | Final integration and release | Shared; Muhammad Ali lead | T09-T14 | Full E2E, green CI, reviewed release PR, v1.0.0 |

## Remote creation checklist

- [ ] Authenticate GitHub connector as writtenByali.
- [ ] Confirm write access to shahzad-tech1/idea-validator.
- [ ] Create T01-T15 issues from this table.
- [ ] Link each implementation PR to its issue.
- [ ] Add the second student as reviewer where required.
- [ ] Record issue URLs in this file and in the task tracker.

