# T11 Kubernetes Deployment Report

## Manifest inventory

The `k8s/` directory contains a namespace, M11/platform ConfigMaps, a
placeholder-only Secret template, 15 application Deployments, Postgres and
Redis StatefulSets with PVC templates, ClusterIP Services, two CronJobs, an
Ingress, and NetworkPolicies.

All application HTTP workloads declare `/health` liveness and `/ready`
readiness probes, CPU/memory requests and limits, and rolling Deployments.
M11 rules are mounted from `m11-verdict-rules`; the browser-facing API URL is
provided by `m1-runtime-config` and should be changed for the target Ingress.

## Validation and operations

```bash
kubeconform -strict -summary k8s/*.yaml
kubectl apply --dry-run=client --validate=strict -f k8s/
kubectl apply -f k8s/
kubectl get pods -n idea-validator
kubectl rollout status deployment/m1-gateway -n idea-validator
kubectl rollout undo deployment/m1-gateway -n idea-validator
```

NetworkPolicy verification requires a CNI that enforces NetworkPolicy (for
example, Calico or Cilium):

```bash
kubectl run net-test --rm -it --restart=Never -n idea-validator \
  --image=curlimages/curl -- curl --connect-timeout 3 https://example.com
kubectl exec deploy/m5-tool-layer -n idea-validator -- \
  wget -q -O- --timeout=3 https://example.com
```

The first command should fail for a non-M5 pod; the M5 test is expected to be
allowed subject to the M5 domain policy and cluster egress controls.

## Resource sizing

Requests and limits are conservative starting estimates based on service
roles, not measured production observations. After a representative Discover,
Validate, scouting, and ingestion workload, record actual usage with:

```bash
kubectl top pods -n idea-validator
```

Then update the manifests from observed p95 CPU/memory plus headroom. No live
cluster, Metrics Server, NetworkPolicy-capable CNI, rollout output, or
screenshots were available in the development environment for this branch.
