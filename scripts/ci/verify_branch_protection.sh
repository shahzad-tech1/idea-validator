#!/usr/bin/env bash
set -euo pipefail

REPOSITORY="${GITHUB_REPOSITORY:-shahzad-tech1/idea-validator}"
REQUIRED_CHECKS=("CI / secret-scan" "CI / lint" "CI / typecheck" "CI / unit-tests" "CI / contract-tests" "CI / integration-security-eval-e2e" "CI / retrieval-quality" "CI / docker-build-scan" "CI / compose-config" "CI / manifest-validation" "CI / frontend")
command -v gh >/dev/null || { echo "gh is required" >&2; exit 1; }
command -v jq >/dev/null || { echo "jq is required" >&2; exit 1; }
for branch in main dev; do
  protection="$(gh api "repos/${REPOSITORY}/branches/${branch}/protection")"
  approvals="$(printf '%s' "$protection" | jq -r '.required_pull_request_reviews.required_approving_review_count')"
  [[ "$approvals" -ge 1 ]] || { echo "${branch}: at least one approval is required" >&2; exit 1; }
  for check in "${REQUIRED_CHECKS[@]}"; do
    printf '%s' "$protection" | jq -e --arg check "$check" '.required_status_checks.contexts | index($check)' >/dev/null || { echo "${branch}: missing check ${check}" >&2; exit 1; }
  done
done
