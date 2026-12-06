#!/usr/bin/env bash
set -euo pipefail

NAMESPACE="${KUBE_NAMESPACE:-idea-validator}"
[[ "$NAMESPACE" == idea-validator ]] || { echo "Only the provisioned idea-validator namespace is supported" >&2; exit 1; }
[[ -n "${KUBECONFIG:-}" ]] || { echo "KUBECONFIG is required" >&2; exit 1; }
command -v kubectl >/dev/null || { echo "kubectl is required" >&2; exit 1; }
(( $# > 0 )) || { echo "Expected deployment:revision pairs from the current deploy" >&2; exit 1; }
# Validate the complete input before changing anything.
for entry in "$@"; do
  [[ "$entry" =~ ^(frontend|m1-gateway|m2-backend|m3-orchestrator|m4-scouts|m5-tool-layer|m6-knowledge-base|m6i-ingestion|m7-analyst|m8-idea-gen|m9-scorers|m10-scorer|m11-verdict|m12-guardrails|m13-agenticops):[1-9][0-9]*$ ]] || { echo "Invalid rollback target: $entry" >&2; exit 1; }
done
entries=("$@")
failed=0
for ((i=${#entries[@]}-1; i>=0; i--)); do
  service="${entries[i]%:*}"
  revision="${entries[i]##*:}"
  if ! kubectl -n "$NAMESPACE" rollout undo "deployment/${service}" --to-revision="$revision"; then
    echo "Rollback failed for ${service}" >&2
    failed=1
  elif ! kubectl -n "$NAMESPACE" rollout status "deployment/${service}" --timeout="${ROLLOUT_TIMEOUT:-180s}"; then
    echo "Rollback verification failed for ${service}" >&2
    failed=1
  fi
done
exit "$failed"
