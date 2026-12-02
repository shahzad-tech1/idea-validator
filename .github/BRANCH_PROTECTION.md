# GitHub Branch Protection & Manual Setup Instructions

> **Current verification:** The connected GitHub account is `Abdullah-SE-bit` with read-only access. The repository is `shahzad-tech1/idea-validator`; the `writtenByali` identity is not connected. Remote writes and direct protection API inspection are therefore unavailable.
>
> The GitHub connector reported an active `protect-main` ruleset: pull requests are required, deletion and non-fast-forward updates are blocked, but required approvals are currently 0 and no required status checks are configured. This does not yet satisfy the project’s target of one review from the other student and required CI checks. Verify and update it under `writtenByali` before release.

## 1. Required Collaborator Setup
1. Go to **GitHub -> Settings -> Collaborators** on `shahzad-tech1/idea-validator`.
2. Invite **Muhammad Ali** as a collaborator with **Write** (or **Admin**) access and have him accept the invite.
3. Update `.github/CODEOWNERS` with Muhammad Ali's exact GitHub username.

## 2. Create `dev` Integration Branch
After `chore/initial-harness` is merged into `main`:
```bash
git checkout main
git pull origin main
git checkout -b dev
git push -u origin dev
```

## 3. Configure Branch Protection Rules (`main` and `dev`)
Go to **Settings -> Branches -> Add branch protection rule** (or Rulesets) for **both `main` and `dev`**:
- [ ] **Require a pull request before merging** on `main` (Guide requirement) and on `dev` (team integration policy)
  - [ ] Require approvals: **1**
  - [ ] Dismiss stale pull request approvals when new commits are pushed
- [ ] **Require status checks to pass before merging**
  - [ ] Require branches to be up to date before merging
  - [ ] Select required GitHub Actions checks (once `.github/workflows/ci.yml` runs in Task 13)
- [ ] **Require conversation resolution before merging**
- [ ] **Do not allow bypassing the above settings** (include administrators if applicable, or ensure neither student pushes directly)
- [ ] **Block force pushes** and **block branch deletions**

## 4. Merge Conflict Evidence Exercise (Required for Submission)
Follow the exact steps in [CONTRIBUTING.md](../CONTRIBUTING.md#L51-L58) to intentionally produce, resolve in the task branch, and screenshot one merge-conflict PR.
