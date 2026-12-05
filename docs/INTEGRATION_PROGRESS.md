# Integration progress

Date: 2026-12-05 (Asia/Karachi)

This document records the repository integration work performed on the isolated
`integrate/t06-dev` worktree. The user worktree and existing model artifacts were
left untouched.

## Branch inventory

- Integration base: `origin/dev` at `c4145db`.
- Safety reference: `backup/dev-before-integration` points to that original dev tip.
- Integrated branch: `integrate/t06-dev`.
- The prepared T06 chain already contained the earlier feature work. It was
  merged in dependency order into the isolated branch with `--no-ff`; every
  merge completed without conflicts.
- Included branch tips: `feat/t03-shared-schemas`, `feat/t04-verdict-engine`,
  `feat/t05-m2-backend`, `feat/t06-agents`, `feat/t07-scouts-analyst`,
  `feat/t08-tool-layer`, `feat/t09-knowledge-base`, `feat/t10-idea-generator`,
  `feat/t11-orchestrator`, `feat/t12-agenticops`, `feat/t13-Jenkins`,
  `feat/t15-final`, `feat/t15-gateway-e2e`, `feat/t15-profile-binding`,
  `feat/t15-workflow-execution`, and `feat/t06-reviewable-data`.
- `main` was not merged. `chore/initial-harness` was excluded because it is
  outside the feature ancestry. T02 and the already-landed T13 CI work were
  already represented in `dev`.

## Integration fixes

1. Added the authenticated M1 `/ops/dashboard` gateway proxy to M13 and added
   the Vite `/ops` development proxy. This makes the existing AgenticOps UI
   route reachable through the public gateway.
2. Wired M3 to try M10 when `M10_URL` is explicitly configured. Invalid or
   unavailable M10 responses produce a trace event and use the existing M9
   fallback. The fallback preserves the shared schema and evidence-citation
   checks; it does not invent scores.
3. Added Compose/Kubernetes service URLs for M10 and M13 and documented the
   actual M10 local/hosted environment variable names. Model weights, adapter
   files, and hosted credentials remain external deployment inputs.
4. Added optional `card_id` and `retrieved_at` fields to the frontend evidence
   type so it matches the shared backend contract.
5. Added the T06 public evidence and training support files required for a clean
   checkout to collect and run the repository tests. No secrets, virtualenvs,
   model weights, or hosted credentials were added.
6. Normalized content-bound rubric handling across Windows line endings while
   retaining the recorded provenance digest. This keeps approved rubric
   verification reproducible on Windows and CI.
7. Redacted one credential-like Mapbox token found inside a retained public HN
   archive body. The archive body was re-hashed and every receipt/provenance
   reference was updated; the archive verifier still matches all 300 comments.

## Verification so far

- Full Python suite after the final regression test: 444 passed, 1 warning.
- Focused workflow/M10/integration suite after the wiring changes: 57 passed,
  1 warning.
- Ruff 0.8.4 check on tracked Python files: passed.
- Mypy 1.13 on `services`: passed with no issues.
- Frontend: `npm ci`, lint, typecheck, Vitest (33 tests), and production build
  passed.
- Compose configuration: `docker compose -f docker-compose.yml config --quiet`
  passed.
- Kubernetes manifests: 9 files and 45 YAML documents parsed successfully with
  `yaml.safe_load_all`.
- Verdict tuning, AgenticOps replay, and retrieval gates passed in the existing
  local evidence run.
- HN archive verification: 100/100 threads and 300/300 comments matched after
  the documented redaction.
- GitHub Actions run `47523489403` passed all 25 jobs on commit `4416337`,
  including unit tests, secret scan, frontend checks, manifest validation, and
  every Python/frontend Docker build plus Trivy scan.

## Environment blockers and next action

The local Docker engine is unavailable (`dockerDesktopLinuxEngine` named pipe
is missing), so image builds and Trivy scans cannot be claimed locally. The
configured Kubernetes endpoint is also unavailable, so `kubectl apply
--dry-run=client --validate=strict` cannot contact a cluster. These are recorded
as blockers, not converted into passing results.

The branch is pushed and PR #30 is open against `dev`. The PR was not merged;
no protected-branch bypass or merge to `main` was performed.
