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

T11 provides flat manifests. The commands below are for a separately authorized
platform administrator, after replacing the Secret template through an approved
secret-management process. Never apply the Secret template over live Secrets.
Jenkins does not run these commands:

```bash
kubeconform -strict -summary k8s/*.yaml
 # Validate and provision selected, reviewed non-Secret manifests separately.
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

### Automatic delivery after merging into main

Configure a Jenkins **Multibranch Pipeline** for this repository with
`Jenkinsfile` as its script path. Discover the protected `main` branch and
enable periodic multibranch indexing so Jenkins can discover the first
release even if no branch build has registered its triggers yet. Once
Jenkins loads this Jenkinsfile, the branch job also polls Git about every
five minutes. The controller can stay on localhost because polling uses an
outbound Git connection.

Merge the CD change through `dev` into `main`. A new commit on protected
`main` can trigger the build, scan, push, rollout and smoke-test stages
after validation. Push, rollout and smoke tests are restricted to `main`.
The nightly timer runs evaluation without deploying. Branch discovery or
a manual build of `main` can also deploy, so configure the delivery job
only when the target is ready.

Before enabling delivery, configure a trusted build agent, `IMAGE_REGISTRY`,
the `idea-validator-registry` login and the `idea-validator-kubeconfig` file
credential with the restricted rollout identity. Ensure the namespace and
all required Deployments already exist with rollout history. The pipeline
does not provision the cluster, registry, Jenkins job or credentials.
Verify the first release in Jenkins by matching its build description to
the merge commit and checking the rollout and smoke-test stages.

### Jenkins image rollout boundary

A platform administrator must separately provision the namespace, workloads,
policies and Secrets before Jenkins runs. The example Role and RoleBinding in
`ops/jenkins/` are based on the recovery plan; the binding is valid only if the
verified Jenkins identity is that service account. Provision authorization
separately and use a supported short-lived identity. Jenkins does not apply
manifests, manage Secrets, create resources, or update CronJob images.
Manifest changes and database migrations need a separate controlled process.

Deployment is limited to `idea-validator`. For each existing Deployment, the
script records its image and revision, skips changes to an already matching
image, and refuses an update if no prior revision is available. On failure it
attempts to undo successfully changed Deployments in reverse order to their
recorded revisions and checks rollout status, preserving the original failure.
A missing or pruned ReplicaSet can prevent rollback. A failed or interrupted
API request can have an ambiguous outcome, and agent termination can prevent
the failure handler from running; inspect rollout state manually in those cases.
Only one deployer should modify these workloads during a run; Jenkins's
concurrency setting does not exclude other jobs or operators. Smoke tests run
later and do not trigger automatic rollback. Rollback does not undo database,
configuration, Secret, CronJob, or registry changes.

Deployment patch permission allows changes to the entire pod template and can
indirectly expose namespace Secrets or privileged identities. Use a dedicated
namespace, trusted deploy agents and protected jobs, and enforce image-only
changes, trusted immutable images and pod security with fail-closed admission
controls. ReplicaSet listing reveals pod-template metadata; keep secrets out of
pod templates. The supplied role is preparation, not proof of isolation.

Before use, validate the exact kubectl version and its named list/watch field
selectors, role permissions, admission behavior and real rollout/rollback in an
isolated test cluster with the intended identity. Offline tests cannot prove
Kubernetes authorization or controller behavior. No cluster was used to
prepare this change.
