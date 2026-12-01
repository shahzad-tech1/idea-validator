# Task 11: Kubernetes Deployment, NetworkPolicy & Rollout/Rollback

- **Status:** `NOT STARTED`
- **Schedule:** Day 4
- **Assigned Student:** Shahzad Ahmad (`24i-3090`)
- **Responsible Agent:** `devops-engineer`
- **Dependencies:** `T10`

## Objective
Deploy the entire multi-container system to Kubernetes (`k8s/`), enforce M5-only internet egress via `NetworkPolicy`, externalize M11 rules in a `ConfigMap`, measure resource requests/limits, and verify rollout & rollback.

## Requirements
- One container per module running in Kubernetes.
- Liveness (`/healthz`) and readiness (`/readyz`) probes on all service deployments.
- `ConfigMap` for M11 verdict rules (`T_go`, `T_no`, `floor`, weights) and M1 runtime API URL.
- `CronJob` for scheduled M4 Scouts + M6i Ingestion.
- `NetworkPolicy` blocking external internet egress from all pods **except M5 Tool Layer**.
- Measured CPU/memory `requests` and `limits` documented in report.
- Demonstrated rolling update (`rollout`) and rollback (`rollout undo`).

## Implementation Checklist
- [ ] Author `k8s/` manifests (Namespace, ConfigMaps, Secret templates, Deployments, Services, CronJob, NetworkPolicy).
- [ ] Measure pod resource usage under workload to set justified `requests` and `limits`.
- [ ] Apply manifests to K8s cluster and verify all pods `Running` / `Ready`.
- [ ] Execute `NetworkPolicy` egress test (non-M5 pod blocked; M5 pod allowed).
- [ ] Execute rollout + rollback drill and capture required screenshots.

## Acceptance Criteria
- `kubectl apply --dry-run=client -f k8s/` passes with zero errors.
- All pods reach `Running` (`1/1` Ready).
- `NetworkPolicy` test proves non-M5 pods cannot reach external hosts while M5 can.
- Rollout and rollback complete cleanly without downtime errors.

## Required Tests
- Manifest validation (`kubectl apply --dry-run=client`), live pod readiness check, `NetworkPolicy` egress isolation test, rollout/rollback check.

## Expected Deliverables
- `k8s/` directory manifests
- Screenshots: all pods running, rollout & rollback, `NetworkPolicy` test
- Resource measurement notes in `docs/deployment/README.md`
