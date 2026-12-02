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
curl http://localhost:8001/health
curl http://localhost:8080/healthz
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
- **Resource Requests & Limits:** Measured under load and documented in the final report (Task 11 / Task 14).
- **Rollout & Rollback:** Verified via `kubectl rollout status` and `kubectl rollout undo` with captured screenshots.

## 3. CI/CD
- **GitHub Actions:** Runs on every PR to `dev` or `main` (lint, unit/contract tests, secret scan, Docker build validation).
- **Jenkins:** Delivery pipeline (build images, run integration/eval checks, deploy to K8s, nightly AgenticOps evaluation).
