# Task 13: CI/CD Pipelines (GitHub Actions & Jenkins)

- **Status:** `NOT STARTED`
- **Schedule:** Day 4
- **Assigned Student:** Muhammad Ali (`24i-3158`, coord.) & Shared
- **Responsible Agent:** `devops-engineer`
- **Dependencies:** `T10`, `T11`

## Objective
Implement GitHub Actions PR validation workflows, Jenkins delivery & nightly AgenticOps evaluation pipeline (`Jenkinsfile`), verify GitHub branch protection, and execute the intentional merge-conflict PR exercise.

## Requirements
- **GitHub Actions (`.github/workflows/`):** Runs on every PR (lint, type check, unit & contract tests, secret scan, Docker build check).
- **Branch Protection:** `main` and `dev` protected; required status checks + 1 review approval from the other student.
- **Jenkins (`Jenkinsfile`):** Builds Docker images, runs integration/eval checks, deploys to Kubernetes, supports rollback, and runs nightly AgenticOps evaluation.
- **Submission Evidence (Sec. 6):**
  - Protected `main` + PR with required checks screenshot
  - Intentional merge-conflict PR (created & resolved cleanly in task branch) screenshot
  - Green & failing GitHub Actions run screenshots
  - Green & failing Jenkins run screenshots

## Implementation Checklist
- [ ] Create `.github/workflows/ci.yml` for PR validation (no hardcoded tokens).
- [ ] Configure GitHub branch protection on `main` and `dev` and verify remotely.
- [ ] Create `Jenkinsfile` for build -> test -> K8s deploy -> nightly AgenticOps eval.
- [ ] Run intentional merge-conflict PR exercise per `CONTRIBUTING.md` Section 4.
- [ ] Trigger & capture both green and failing runs in GitHub Actions and Jenkins (fixing the temporary failing test afterward).

## Acceptance Criteria
- PRs cannot merge to `dev` or `main` without passing GitHub Actions and 1 peer approval.
- Jenkins pipeline builds, tests, deploys to K8s, and runs nightly eval cleanly.
- All 5 CI/CD screenshot sets captured with one-line captions.

## Required Tests
- Verified PR check failure on intentional lint/test break, followed by green pass.
- Verified Jenkins build failure & recovery pass.

## Expected Deliverables
- `.github/workflows/ci.yml`
- `Jenkinsfile`
- CI/CD & merge-conflict screenshots
