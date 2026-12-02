#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
IMAGE_TAG="${1:?image tag is required}"
REGISTRY="${IMAGE_REGISTRY:?IMAGE_REGISTRY must be set}"
NAMESPACE="${KUBE_NAMESPACE:-idea-validator}"
[[ "$IMAGE_TAG" =~ ^[0-9a-f]{40}$ ]] || { echo "image tag must be a full 40-character commit SHA" >&2; exit 1; }
[[ -n "${KUBECONFIG:-}" ]] || { echo "KUBECONFIG is required" >&2; exit 1; }
SERVICES=(frontend m1-gateway m2-backend m3-orchestrator m4-scouts m5-tool-layer m6-knowledge-base m6i-ingestion m7-analyst m8-idea-gen m9-scorers m10-scorer m11-verdict m12-guardrails m13-agenticops)

command -v kubectl >/dev/null || { echo "kubectl is required" >&2; exit 1; }
TEMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TEMP_DIR"' EXIT
for manifest in "${ROOT_DIR}"/k8s/*.yaml; do
  sed -E "s|idea-validator/([^:]+):dev|${REGISTRY}/\\1:${IMAGE_TAG}|g" "$manifest" > "${TEMP_DIR}/$(basename "$manifest")"
done
kubectl apply -f "$TEMP_DIR/"
for service in "${SERVICES[@]}"; do
  kubectl -n "$NAMESPACE" set image "deployment/${service}" "${service}=${REGISTRY}/${service}:${IMAGE_TAG}"
  kubectl -n "$NAMESPACE" rollout status "deployment/${service}" --timeout="${ROLLOUT_TIMEOUT:-180s}"
done
