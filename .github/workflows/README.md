# GitHub Actions Workflows (CI/CD Skeleton)

> **Status:** Skeleton documentation. Actual PR validation workflow (`.github/workflows/ci.yml`) will be activated in **Task 13** alongside Day 1/Day 4 code & test suites so PR checks execute against real project targets.

## Planned Workflows (Task 13)
1. **`pr-validation.yml` / `ci.yml`** (Trigger: `pull_request` on `dev`, `main`):
   - Python lint (`ruff check`) & type check (`mypy`)
   - Unit & contract tests (`pytest tests/unit tests/contract`)
   - Security / secret pattern check (no keys/tokens/`.env`/weights)
   - Frontend lint & component tests
   - Docker image build validation
2. **Evidence Required (Description Sec. 6):**
   - Screenshot of a **green** GitHub Actions run on a PR
   - Screenshot of a **failing** GitHub Actions run (e.g., temporary test/lint failure caught on PR before fixing)
   - Never store tokens or credentials in workflow files (use `${{ secrets.* }}` only if needed)
