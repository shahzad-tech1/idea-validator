# T15 Final integration report

## Local release audit

T15 was started from `feat/t14-documentation-submission` as the separate branch
`feat/t15-final-integration`. The local regression baseline is 103 Python tests,
20/20 retrieval-gate queries, 2/2 AgenticOps replay cases, and 7 frontend tests;
frontend lint, typecheck, and build also pass.

The repository contains no tracked secrets or model-weight artifacts, and the
T14 report, PDF, ADRs, AI log, contribution table, and screenshot inventory are
present. A fresh-clone smoke audit is provided by `scripts/release/audit_release.py`.

## E2E boundary

The available local gateway contract covers registration, profile versioning,
Discover/Validate run creation, SSE event retrieval, approvals, and metrics.
The full live U1–U10 walkthrough cannot be honestly marked passed because the
gateway Challenge/What-If routes currently return documented HTTP 501 responses,
idea persistence/comparison is still a stub, and no Docker daemon or Kubernetes
cluster is available. Kubernetes pod health, rollout/rollback, NetworkPolicy,
hosted CI, branch protection, release approval, and tag creation therefore remain
**PENDING EXTERNAL EVIDENCE**.

## Release decision

T15 is not release-complete. A release PR from `dev` to `main` must wait for the
missing live E2E flow, peer approval, passing hosted checks, and signed contribution
table.

## Hosted readiness audit (2026-12-04)

GitHub reports that `dev` (`c4145db`) is one commit behind `main` (`ba30980`)
with zero commits ahead. The earlier PR [#22](https://github.com/shahzad-tech1/idea-validator/pull/22)
was merged into `main`. No `v1.0.0` tag or hosted release exists.

The workflow candidate [#29](https://github.com/shahzad-tech1/idea-validator/pull/29)
targets `dev`. It has a conflict-free merge result, remains a draft, and awaits
the requested review from `WrittenByAli`. The candidate's
[GitHub Actions run](https://github.com/shahzad-tech1/idea-validator/actions/runs/47206344476)
failed. The checked-out candidate passed 160 local Python tests and both artifact
audits. Repository-wide Ruff and Mypy still fail.

Before opening a new `dev` to `main` PR, integrate the reviewed task changes into
`dev`, verify the hosted checks and branch protections, complete the
[evidence index](README.md), and reconcile the
[contribution table](../CONTRIBUTIONS.md) with the final history so both students
can sign it. Both students must approve the release before tagging the merged
`main` commit.
