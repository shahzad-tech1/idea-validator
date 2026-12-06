# GitHub Branch Protection & Manual Setup Instructions

> **Verified 2026-12-04:** `WrittenByAli` has write access and `shahzad-tech1` has admin access. Classic protection requires one approval on both `main` and `dev`. Neither branch has required status checks configured. The additional `protect-main` ruleset requires pull requests and blocks deletion and non-fast-forward updates. The project requires peer review and green CI before release.

## 1. Required Collaborator Setup
1. Verify that `WrittenByAli` (Muhammad Ali) has **Write** access under **GitHub -> Settings -> Collaborators**.
2. Update `.github/CODEOWNERS` if the team wants GitHub to request his reviews automatically for the assigned paths.

## 2. Create `dev` Integration Branch
The hosted `dev` branch exists. Check both branch tips before preparing a task or release PR.

```bash
git ls-remote --heads origin main dev
```

## 3. Configure Branch Protection Rules (`main` and `dev`)
Go to **Settings -> Branches -> Add branch protection rule** (or Rulesets) for **both `main` and `dev`**:
- [ ] **Require a pull request before merging** on `main` (Guide requirement) and on `dev` (team integration policy)
  - [ ] Require approvals: **1**
  - [ ] Dismiss stale pull request approvals when new commits are pushed
- [ ] **Require status checks to pass before merging**
  - [ ] Require branches to be up to date before merging
  - [ ] Select these exact checks after the workflow has run successfully:
    - `CI / secret-scan`
    - `CI / lint`
    - `CI / typecheck`
    - `CI / unit-tests`
    - `CI / contract-tests`
    - `CI / retrieval-quality`
    - `CI / docker-build-scan`
    - `CI / manifest-validation`
    - `CI / integration-security-eval-e2e`
    - `CI / compose-config`
    - `CI / frontend`
- [ ] **Require conversation resolution before merging**
- [ ] **Do not allow bypassing the above settings** (include administrators if applicable, or ensure neither student pushes directly)
- [ ] **Block force pushes** and **block branch deletions**

## 4. Merge Conflict Evidence Exercise (Required for Submission)
Follow the exact steps in [CONTRIBUTING.md](../CONTRIBUTING.md#L51-L58) to intentionally produce, resolve in the task branch, and screenshot one merge-conflict PR.

## 5. Read-only verification

After an administrator configures the rules, verify both branches without
printing credentials:

```bash
GITHUB_REPOSITORY=shahzad-tech1/idea-validator ./scripts/ci/verify_branch_protection.sh
```

The command fails closed when either branch lacks one approval or any required
status check. Hosted GitHub/Jenkins runs and screenshots must be captured by a
repository administrator and are not represented by local test output.
