# Task 15: Final Integration, E2E Demo & Release (`dev -> main`)

- **Status:** `NOT STARTED`
- **Schedule:** Day 5
- **Assigned Student:** Shared (Muhammad Ali lead)
- **Responsible Agent:** `qa-engineer`
- **Dependencies:** `T09`–`T14`

## Objective
Execute full end-to-end integration on Kubernetes, fix any remaining bugs, rehearse the project demo (both students able to explain the entire system), merge `dev -> main` via Release PR, and package GCR submission.

## Requirements
- All modules M1–M14 integrated and healthy in Kubernetes.
- All user capabilities U1–U10 verified live on deployed system.
- Release PR (`dev -> main`) passes all CI checks and receives approval from the other student.
- Repository is clean, self-contained, and accessible to markers (no uncommitted local-only fixes, no secrets, no committed model weights).

## Implementation Checklist
- [ ] Run full E2E suite against deployed Kubernetes cluster (U1–U10).
- [ ] Fix any integration bugs via task branches targeting `dev`.
- [ ] Verify `tasks/00-index.md` shows all tasks `DONE` with evidence.
- [ ] Open Release PR `dev -> main`, verify CI green, get peer approval, merge cleanly.
- [ ] Verify fresh clone + `README.md` startup instructions work for an external evaluator.
- [ ] Submit GitHub link, PDF report, screenshots, logs, ADRs, and signed contribution table on GCR.

## Acceptance Criteria
- Zero failing tests or degraded pods on `main`.
- Both students can walk through M1–M14, Discover/Validate flows, M11 math, fine-tuning, AgenticOps, and K8s/CI setup.

## Required Tests
- Full regression + live K8s E2E walkthrough covering U1–U10.

## Expected Deliverables
- Stable, deployable `main` branch on GitHub
- Complete GCR submission package
