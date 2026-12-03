# T15 workflow execution evidence

Branch: `feat/t15-workflow-execution`. New commits use Shahzad Ahmad's verified
GitHub noreply identity and are pushed with the `shahzad-tech1` account.

Implemented gateway background dispatch to M3, streamed progress, bounded internal
HTTP calls, evidence retrieval, scoped candidate generation, six-dimension scoring,
M11 verdict computation, completed/failed results, and frontend verdict delivery.
The local evidence rubric remains provisional. M11 abstains for that fallback;
validated scoring can be supplied through `M9_URL`. No trained model is claimed.

Validation of the final code:

- Python regression: 160 passed, one Starlette/httpx deprecation warning.
- Frontend: 21 tests passed; ESLint, TypeScript and production Docker build passed.
- Retrieval fixture gate: 20 queries, recall@5 1.0, citation rate 1.0.
- AgenticOps fixture replay: 2/2 passed.
- Built and started gateway, M3, M6, M8, M9 and frontend images in Docker Compose.
- All 17 Compose services healthy.
- `python scripts/release/smoke_workflows.py` passed signup/profile/Discover/Validate,
  polling, six-dimension result validation and terminal SSE over real local HTTP.
  Both default-corpus verdicts were `INSUFFICIENT EVIDENCE` with zero evidence.
- Tests exercise actual M3/M6/M8/M9/M11 routes with temporary test-only source cards
  and recorded scorer responses, ranking, malformed responses, unknown/missing
  citations, retries, ownership, stale profiles and terminal failures.

Limits: the default KB is empty, the scorer is a conservative rule-based fallback,
and account/run results remain in memory. Kubernetes gateway replicas are limited
to one until durable storage is connected. Minikube was stopped during this task;
the updated feature was validated live in Compose, not redeployed to Kubernetes.
The repository-wide Mypy command still fails on pre-existing hyphenated service
package names. Repository-wide Ruff also has existing findings outside this slice.
No release merge or approval bypass was performed.
