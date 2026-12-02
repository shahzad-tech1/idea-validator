# Deployment & Platform Guide

> **Owner:** Shahzad Ahmad (Docker / K8s) & Muhammad Ali (CI/CD / Jenkins coordination)

## 1. Container Strategy
- One Docker image per module (`>= 6` distinct service images required; target full M1–M13 separation + M6i CronJob).
- Local development orchestrated via `docker-compose.yml` (Task 10).
- Every HTTP service exposes `/health` (liveness) and `/ready` (readiness).

## 1.1 Local Compose workflow (T10)

The canonical local stack is `docker-compose.yml`. It includes Postgres,
Redis, the 13 application modules, M6i ingestion, and the frontend. Runtime
configuration is supplied through environment variables; `.env` files and
model weights are never copied into images.

```bash
docker compose config
docker compose build
docker compose up -d
docker compose ps
curl http://localhost:8000/health
curl http://localhost:3000/health
curl http://localhost:3000/ready
docker compose down
```

The frontend receives `M1_API_BASE_URL` at container startup and writes it to
`config.js`, so the same image can move between environments without a rebuild.
Postgres and Redis use named volumes. Application services share only the
internal Compose network; M5 is the designated external-fetch boundary.

## 2. Kubernetes (`k8s/`)
- **ConfigMaps & Secrets:** M11 verdict rules (`T_go`, `T_no`, `floor`, weights) stored in a Kubernetes `ConfigMap`; runtime API URL injected into M1; secrets never committed to Git.
- **CronJobs:** M4 Scout scheduled ingestion & M6i indexing jobs.
- **NetworkPolicy:** Default egress restricted; **only M5 (Tool Layer)** pods are permitted outbound internet access.
- **Resource Requests & Limits:** Initial estimates are configured; measured values remain pending a representative cluster load test.
- **Rollout & Rollback:** Commands are provided; live verification and screenshots remain pending an accessible cluster.

T11 provides flat manifests that can be validated and applied with:

```bash
kubeconform -strict -summary k8s/*.yaml
kubectl apply --dry-run=client --validate=strict -f k8s/
kubectl apply -f k8s/
kubectl rollout status deployment/m1-gateway -n idea-validator
kubectl rollout undo deployment/m1-gateway -n idea-validator
```

The `m5-tool-layer-external-egress` policy is the only public egress policy;
all other pods are restricted to same-namespace traffic and cluster DNS.
M13 can be configured with `M13_TRACE_DB_PATH` for durable trace storage. Its
dashboard and trace endpoints should remain internal or be exposed through an
authenticated gateway proxy.
Resource values are initial estimates and must be recalibrated using
`kubectl top pods -n idea-validator` under representative workload.

## 3. CI/CD
- **GitHub Actions:** Runs on every PR to `dev` or `main` (lint, unit/contract tests, secret scan, Docker build validation).
- **Jenkins:** Delivery pipeline (build images, run integration/eval checks, deploy to K8s, nightly AgenticOps evaluation).
