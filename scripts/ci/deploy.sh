#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
IMAGE_TAG="${1:?image tag is required}"
REGISTRY="${IMAGE_REGISTRY:?IMAGE_REGISTRY must be set}"
NAMESPACE="${KUBE_NAMESPACE:-idea-validator}"
[[ "$IMAGE_TAG" =~ ^[0-9a-f]{40}$ ]] || { echo "image tag must be a full 40-character commit SHA" >&2; exit 1; }
[[ -n "${KUBECONFIG:-}" ]] || { echo "KUBECONFIG is required" >&2; exit 1; }
[[ "$NAMESPACE" == idea-validator ]] || { echo "Only the provisioned idea-validator namespace is supported" >&2; exit 1; }
command -v kubectl >/dev/null || { echo "kubectl is required" >&2; exit 1; }
SERVICES=(frontend m1-gateway m2-backend m3-orchestrator m4-scouts m5-tool-layer m6-knowledge-base m6i-ingestion m7-analyst m8-idea-gen m9-scorers m10-scorer m11-verdict m12-guardrails m13-agenticops)
changed=()
rollback_on_failure() {
  local original=$?
  trap - EXIT
  if (( original != 0 && ${#changed[@]} > 0 )); then
    echo "Deployment failed; rolling back changed deployments." >&2
    "$SCRIPT_DIR/rollback.sh" "${changed[@]}" || echo "Rollback failed; manual investigation required." >&2
  fi
  exit "$original"
}
trap rollback_on_failure EXIT
for service in "${SERVICES[@]}"; do
  # Read the image and current revision before making any change. A revision is
  # required even on first deployment: without history we cannot safely undo.
  current="$(kubectl -n "$NAMESPACE" get "deployment/${service}" -o "jsonpath={.spec.template.spec.containers[?(@.name==\"${service}\")].image}")"
  revision="$(kubectl -n "$NAMESPACE" get "deployment/${service}" -o 'jsonpath={.metadata.annotations.deployment\.kubernetes\.io/revision}')"
  [[ -n "$current" ]] || { echo "Missing container image for ${service}" >&2; exit 1; }
  target="${REGISTRY}/${service}:${IMAGE_TAG}"
  if [[ "$current" == "$target" ]]; then
    echo "${service} already uses the requested image; verifying rollout."
    kubectl -n "$NAMESPACE" rollout status "deployment/${service}" --timeout="${ROLLOUT_TIMEOUT:-180s}"
    continue
  fi
  [[ "$revision" =~ ^[1-9][0-9]*$ ]] || { echo "No rollback revision for ${service}; provision rollout history first." >&2; exit 1; }
  kubectl -n "$NAMESPACE" set image "deployment/${service}" "${service}=${target}"
  changed+=("${service}:${revision}")
  kubectl -n "$NAMESPACE" rollout status "deployment/${service}" --timeout="${ROLLOUT_TIMEOUT:-180s}"
done
