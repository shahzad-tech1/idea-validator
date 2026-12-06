#!/usr/bin/env bash
# Smoke test via kubectl port-forward (works from within any container that has kubectl + KUBECONFIG).
# Used by Jenkins to test the deployed gateway without requiring host network access.
set -euo pipefail

NAMESPACE="${KUBE_NAMESPACE:-idea-validator}"
LOCAL_PORT="${SMOKE_LOCAL_PORT:-38000}"
FORWARD_PID=""

cleanup() {
    [[ -n "$FORWARD_PID" ]] && kill "$FORWARD_PID" 2>/dev/null || true
}
trap cleanup EXIT

echo "Starting port-forward for m1-gateway..."
kubectl -n "$NAMESPACE" port-forward service/m1-gateway "$LOCAL_PORT":8000 &
FORWARD_PID=$!
sleep 5

echo "Running smoke test on http://localhost:$LOCAL_PORT ..."
for path in /health /ready; do
    curl --fail --silent --show-error --retry 5 --retry-delay 3 "http://localhost:${LOCAL_PORT}${path}" >/dev/null
    echo "PASS: ${path}"
done
echo "Smoke tests passed."
