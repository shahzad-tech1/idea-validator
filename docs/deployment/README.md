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

Set `API_TOKEN_SECRET` in the environment from a secret manager before running
Compose. Use a unique random secret of at least 32 characters; for example,
generate one with `openssl rand -hex 32`. Do not commit it.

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
Compose runs migrations before starting the gateway against PostgreSQL.
For Kubernetes, run the same `alembic upgrade head` command as a controlled
deployment job using the gateway image and its database secret. The gateway
persists accounts, profiles, and idea versions using `DATABASE_URL`; live run
events are held in process memory and require a single gateway replica.

Compose fixes the gateway's `APP_ENV` to `production`, so it refuses to start
if `API_TOKEN_SECRET` is missing, too short, or a known development default.
Share the same secret across gateway replicas. Kubernetes requires the
`idea-validator-secrets` Secret to contain `API_TOKEN_SECRET` and `DATABASE_URL`.
Direct local development without `APP_ENV=production` retains the development
default and must not be exposed as a production service.

Tokens currently have no expiry or individual server-side revocation. Signing
out clears the browser's copy, but a copied token remains valid. Rotating the
shared signing secret invalidates every existing session. Individual revocation
requires a durable session store and a logout endpoint shared by all replicas;
until those exist, use secret rotation when a token may have been compromised.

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
dashboard and trace endpoints must remain internal: dashboard metrics span all
users and the gateway currently has no operator role to authorize access.
Resource values are initial estimates and must be recalibrated using
`kubectl top pods -n idea-validator` under representative workload.

## 3. CI/CD
- **GitHub Actions:** Runs on every PR to `dev` or `main` (lint, unit/contract tests, secret scan, Docker build validation).
- **Jenkins:** Delivery pipeline (build images, run integration/eval checks, deploy to K8s, nightly AgenticOps evaluation).
