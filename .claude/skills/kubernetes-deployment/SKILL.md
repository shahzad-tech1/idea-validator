---
name: kubernetes-deployment
description: K8s manifests (ConfigMaps, CronJobs, NetworkPolicy M5-only egress, measured requests/limits) and rollout/rollback verification.
---

# Kubernetes Deployment Skill

## Required Manifests (`k8s/`)
- `00-namespace.yaml` (`idea-validator` namespace)
- `01-configmaps.yaml` (M11 `verdict_rules.yaml` ConfigMap + M1 `M1_API_BASE_URL` runtime ConfigMap)
- `02-secrets.example.yaml` (template only — never commit real secrets)
- `03-postgres-redis.yaml` (StatefulSet/Deployments + PVCs + Services)
- `04-services/*.yaml` (Deployments + Services for M1–M13, all with `livenessProbe: /healthz`, `readinessProbe: /readyz`, measured `resources.requests` & `resources.limits`)
- `05-cronjobs.yaml` (M4 Scout + M6i Ingestion scheduled CronJob)
- `06-networkpolicy.yaml` (Default egress isolation; only `app: m5-tool-layer` allowed external internet)

## NetworkPolicy Reference Pattern
1. Apply default egress policy to all pods in namespace allowing:
   - DNS (`UDP/TCP 53` to `kube-dns`)
   - Intra-namespace pod-to-pod traffic
2. Apply egress exception policy matching `podSelector: { matchLabels: { app: m5-tool-layer } }` allowing TCP `80`/`443` to `0.0.0.0/0` (excluding RFC1918/cluster/metadata `169.254.169.254/32` if desired).

## Verification & Evidence Commands (Task 11)
- Validate: `kubectl apply --dry-run=client -f k8s/`
- Pods running: `kubectl get pods -n idea-validator -o wide`
- Measure resources: `kubectl top pods -n idea-validator` (document how requests/limits were set)
- NetworkPolicy test:
  - `kubectl exec -n idea-validator deploy/m3-orchestrator -- curl -I --max-time 5 https://news.ycombinator.com` (MUST fail/timeout)
  - `kubectl exec -n idea-validator deploy/m5-tool-layer -- curl -I --max-time 5 https://news.ycombinator.com` (MUST succeed)
- Rollout & rollback:
  - `kubectl set image deployment/m11-verdict-engine ...` -> `kubectl rollout status ...`
  - `kubectl rollout undo deployment/m11-verdict-engine` -> capture screenshot
