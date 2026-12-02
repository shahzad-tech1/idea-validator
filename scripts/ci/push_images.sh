#!/usr/bin/env bash
set -euo pipefail

IMAGE_TAG="${1:?image tag is required}"
REGISTRY="${IMAGE_REGISTRY:?IMAGE_REGISTRY must be set}"
[[ "$IMAGE_TAG" =~ ^[0-9a-f]{40}$ ]] || { echo "image tag must be a full 40-character commit SHA" >&2; exit 1; }
SERVICES=(m1-gateway m2-backend m3-orchestrator m4-scouts m5-tool-layer m6-knowledge-base m6i-ingestion m7-analyst m8-idea-gen m9-scorers m10-scorer m11-verdict m12-guardrails m13-agenticops frontend)

command -v docker >/dev/null || { echo "docker is required" >&2; exit 1; }
[[ -n "${REGISTRY_USER:-}" && -n "${REGISTRY_PASSWORD:-}" ]] || { echo "registry credentials are required" >&2; exit 1; }
printf '%s' "$REGISTRY_PASSWORD" | docker login "$REGISTRY" --username "$REGISTRY_USER" --password-stdin
trap 'docker logout "$REGISTRY" >/dev/null 2>&1 || true' EXIT
for service in "${SERVICES[@]}"; do
  docker push "${REGISTRY}/${service}:${IMAGE_TAG}"
done
