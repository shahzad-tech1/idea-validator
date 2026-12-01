---
name: kubernetes-deployment
description: Deploy M1-M14 to Kubernetes with ConfigMaps, CronJobs, NetworkPolicy (M5-only egress), measured requests/limits, rollout and rollback.
---

# Kubernetes Deployment Skill

## Manifest Checklist (`k8s/`)
- `ConfigMap` for M11 verdict rules (`T_go`, `T_no`, `floor`, weights) and M1 runtime API URL.
- `Secret` templates (never commit real secrets).
- `Deployments` & `Services` for each module with `livenessProbe` (`/healthz`) and `readinessProbe` (`/readyz`).
- `CronJob` for M4 Scouts + M6i Ingestion.
- **Measured `resources.requests` and `resources.limits`** on every container (document how values were measured for the report).
- **`NetworkPolicy`:** Default-deny external egress; allow DNS + internal cluster traffic + external internet egress **ONLY from M5 (`app=m5-tool-layer`)**.

## Verification Commands
- `kubectl apply --dry-run=client -f k8s/`
- `kubectl get pods -A`
- `kubectl rollout status deployment/<name>`
- `kubectl rollout undo deployment/<name>`
- **NetworkPolicy Test:** Exec into a non-M5 pod (e.g., M3/M4) and confirm outbound internet request fails/times out, while M5 succeeds.
