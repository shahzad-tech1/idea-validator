# Contributing & Git Workflow

This repository follows strict two-person collaboration rules for CS4032.

## 1. Branch Policy

| Branch / Rule | Policy |
|---|---|
| `main` | Protected. **No direct pushes.** Deployable, stable release state only. |
| `dev` | Protected. **No direct pushes.** Integration branch for completed tasks. |
| Task branches | One focused branch per task, always created from latest `dev`. |
| Task PR target | Always **`dev`** *(note: initial `chore/initial-harness` targets `main`, then `dev` is created from `main`)*. |
| Release PR | **`dev -> main`** only when both team members approve the release. |
| PR Approval | **1 approval from the other student** required. No self-merging. |
| CI Checks | All required GitHub Actions checks must pass before merge. |
| Merge Strategy | **Squash merge** preferred (except where merge commit is needed for conflict evidence). |

### Branch Naming
- `feat/<feature>` — new module or capability (e.g., `feat/verdict-engine`)
- `fix/<bug>` — bug fix (e.g., `fix/kb-dedup`)
- `test/<feature>` — test suites or eval sets (e.g., `test/orchestrator-timeouts`)
- `docs/<documentation>` — docs, ADRs, reports (e.g., `docs/architecture`)
- `chore/<maintenance>` — harness, tooling, CI/CD (e.g., `chore/initial-harness`)

## 2. Conventional Commits
Format: `<type>(<scope>): <short imperative summary>`

Examples:
- `feat(verdict): implement go no-go engine`
- `fix(kb): remove duplicate evidence`
- `test(orchestrator): add timeout scenarios`
- `docs(architecture): document service boundaries`
- `chore(k8s): add m5 egress networkpolicy`

## 3. Standard Task Workflow
1. Ensure local `dev` is up to date:
   ```bash
   git checkout dev
   git pull origin dev
   ```
2. Create a fresh branch for one task:
   ```bash
   git checkout -b feat/<task-short-name>
   ```
3. Implement, write tests, update `docs/AI_USAGE_LOG.md` if AI tools were used.
4. Run local checks (tests, lint, schema validation).
5. Push branch and open a PR targeting `dev` referencing the GitHub Issue (`Closes #<issue-number>`).
6. Request review from the other student; resolve any conflicts inside your task branch (never by editing `dev` directly).
7. Once CI is green and approved, squash-merge into `dev`.

## 4. Required Merge-Conflict Exercise (Submission Evidence)
Per project submission requirements (Description Sec. 6), we must capture a screenshot of a **merge-conflict pull request**:
1. Create a GitHub Issue for a small shared documentation/config task (e.g., updating a shared section in `docs/architecture/README.md` or `docs/CONTRIBUTIONS.md`).
2. Student A creates `docs/conflict-part-a` from `dev`, edits a specific block of lines, merges PR #A into `dev`.
3. Student B creates `docs/conflict-part-b` from the **older** `dev` commit, edits the **exact same lines**, pushes, and opens PR #B into `dev`.
4. GitHub marks PR #B as having merge conflicts.
5. Student B pulls `origin/dev` into `docs/conflict-part-b`, resolves the conflict cleanly locally (`git merge origin/dev`), commits the resolution, and pushes to PR #B.
6. Capture screenshot of the resolved merge-conflict PR + checks passing, then get Student A's approval and merge.

## 5. Security Hygiene
- **Never** commit `.env`, API keys, tokens, passwords, private user data, or model weights.
- Never embed GitHub tokens or credentials in scripts, workflows, or documentation.
