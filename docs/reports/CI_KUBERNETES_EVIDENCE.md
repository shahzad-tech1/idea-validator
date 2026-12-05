# CI/CD and Kubernetes evidence

Use the IDs from the [screenshot inventory](README.md). For every capture,
record the run or PR URL, exact commit SHA, outcome, and capture time in UTC.
For Kubernetes, record the context, namespace, image tag, and rollout revision.
Review screenshots and logs for credentials and private infrastructure details
before sharing them.

## GitHub Actions (S01–S04)

- S01: Capture the active `main` rule and the PR Checks tab, showing the required
  jobs and approval. S02: Capture the practice PR before and after conflict
  resolution, including its final checks and resolution commit.
- S03: Open a completed green run for the intended commit and capture its
  summary and job list. S04: Open the failed run and expand the failing step
  or workflow annotation. On a disposable PR branch, a temporary failing test
  followed by a repair gives a traceable failure and recovery pair.
- For text evidence, run `gh run view RUN_ID --repo OWNER/REPO --json headSha,conclusion,jobs,url`
  and `gh run view RUN_ID --repo OWNER/REPO --log-failed` as appropriate.
  The manifest-validation job also uploads a transcript when its validation
  step starts. Use the Actions run's Artifacts section to download it.

Two public screenshots were captured on 2026-12-04. The [older green run](evidence/S03-github-actions-historical-success.png)
passed the historical PR Validation CI at `6be89766ca326826cb2c654e9f754398abdea16d`.
The [failed run](evidence/S04-github-actions-workflow-failure.png) at
`9044477db61544a0a0f16ba034a0096a68f25eae` shows the invalid job-level
`hashFiles()` annotation. GitHub created zero jobs for that run.
The [green run](https://github.com/shahzad-tech1/idea-validator/actions/runs/46924961104)
and [failed run](https://github.com/shahzad-tech1/idea-validator/actions/runs/47206344476)
precede the workflow changes in this checkout.

## Jenkins (S05–S06)

Use a configured Jenkins multibranch job on a Linux agent with Python 3.11
and venv support, Node 20, Docker, Trivy, and kubectl. A delivery build also
needs the configured registry and kubeconfig credentials and a smoke-test URL.
Open the build's stage view and capture the build number, stage results and
commit SHA from the build description. Save the relevant Console Output and
the archived JSON from the same build. Capture a successful delivery including
smoke tests, then a failed delivery with the failed stage visible. Capture a
rollback decision only for an actual deploy-stage failure and run that drill
against an isolated staging namespace. No accessible Jenkins URL was configured
in the capture environment.

## Kubernetes (S07–S10)

Use an accessible staging cluster with the application deployed. Run the
read-only collector with a new output file for each snapshot.

```bash
python scripts/ci/capture_kubernetes_evidence.py --context STAGING_CONTEXT --namespace idea-validator --output eval/results/k8s-baseline.txt
```

- S07: Capture the pod table, including readiness. S08: After a planned image
  update, capture `kubectl --context STAGING_CONTEXT -n idea-validator rollout status deployment/m1-gateway --timeout=180s`
  and rerun the collector with `k8s-rollout.txt` to record the image and revision.
- S09: In staging, record the previous revision, perform the authorized
  `kubectl --context STAGING_CONTEXT -n idea-validator rollout undo deployment/m1-gateway --to-revision=REVISION`,
  wait for rollout status and rerun with `k8s-rollback.txt`. Capture the
  restored image and the newly recorded rollback revision together.
- S10: Use the [NetworkPolicy drill](T11_KUBERNETES_REPORT.md#validation-and-operations)
  on a CNI that enforces egress rules. Capture the denied and permitted probes
  against the same approved public URL, with each command and exit code visible.

The capture environment's `minikube` API endpoint refused the connection.
Hosted manifest-validation output covers schema and manifest checks.
Pod readiness, rollout, rollback and egress behavior require live-cluster evidence.
