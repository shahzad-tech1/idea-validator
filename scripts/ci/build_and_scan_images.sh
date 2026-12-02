#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
IMAGE_TAG="${1:?image tag is required}"
REGISTRY="${IMAGE_REGISTRY:-idea-validator}"
[[ "$IMAGE_TAG" =~ ^[0-9a-f]{40}$ ]] || { echo "image tag must be a full 40-character commit SHA" >&2; exit 1; }
SERVICES=(m1-gateway m2-backend m3-orchestrator m4-scouts m5-tool-layer m6-knowledge-base m6i-ingestion m7-analyst m8-idea-gen m9-scorers m10-scorer m11-verdict m12-guardrails m13-agenticops frontend)

command -v docker >/dev/null || { echo "docker is required" >&2; exit 1; }
for service in "${SERVICES[@]}"; do
  file="${ROOT_DIR}/docker/${service}.Dockerfile"
  test -f "$file" || { echo "missing Dockerfile: $file" >&2; exit 1; }
  docker build --file "$file" --tag "${REGISTRY}/${service}:${IMAGE_TAG}" "$ROOT_DIR"
  if command -v trivy >/dev/null; then
    trivy image --severity HIGH,CRITICAL --ignore-unfixed --exit-code 1 "${REGISTRY}/${service}:${IMAGE_TAG}"
  elif [[ "${REQUIRE_TRIVY:-true}" == "true" ]]; then
    echo "trivy is required for image scanning" >&2
    exit 1
  fi
done
