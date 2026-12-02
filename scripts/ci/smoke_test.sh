#!/usr/bin/env bash
set -euo pipefail

BASE_URL="${SMOKE_BASE_URL:-http://localhost:8000}"
command -v curl >/dev/null || { echo "curl is required" >&2; exit 1; }
for path in /health /ready; do
  curl --fail --silent --show-error --retry 5 --retry-delay 2 "${BASE_URL}${path}" >/dev/null
done
