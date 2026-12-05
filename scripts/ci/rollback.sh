#!/usr/bin/env bash
set -euo pipefail

NAMESPACE="${KUBE_NAMESPACE:-idea-validator}"
SERVICES=(frontend m1-gateway m2-backend m3-orchestrator m4-scouts m5-tool-layer m6-knowledge-base m6i-ingestion m7-analyst m8-idea-gen m9-scorers m10-scorer m11-verdict m12-guardrails m13-agenticops)
command -v kubectl >/dev/null || { echo "kubectl is required" >&2; exit 1; }
for service in "${SERVICES[@]}"; do
  kubectl -n "$NAMESPACE" rollout undo "deployment/${service}"
  kubectl -n "$NAMESPACE" rollout status "deployment/${service}" --timeout="${ROLLOUT_TIMEOUT:-180s}"
done
