# Git Workflow Rules (Mandatory)

1. **Never push directly to `main` or `dev`.** Both are protected branches.
2. **Branch creation:** Always create a fresh task branch from the latest `dev`:
   - `feat/<feature>`, `fix/<bug>`, `test/<feature>`, `docs/<doc>`, `chore/<task>`
   - *(Sole exception: initial `chore/initial-harness` PR targets `main`, after which `dev` is created from `main`.)*
3. **One branch per task:** Keep each branch and PR small and focused on one GitHub Issue.
4. **PR destination & approval:**
   - Task PRs ALWAYS target `dev`.
   - Release PRs go `dev -> main` only on mutual team approval.
   - Require 1 approval from the other student; never self-merge.
   - Required CI checks must pass before merge.
   - Squash merge preferred.
5. **Conflicts:** Resolve merge conflicts inside the task branch by merging `origin/dev`; never edit `dev` directly.
6. **Conventional Commits:** `<type>(<scope>): <summary>` (e.g., `feat(verdict): implement go no-go engine`).
7. **History protection:** Never force-push, rewrite shared history, or modify/delete `.git` internals.
8. **Honest status:** Never claim GitHub branch protection is configured unless verified directly against the remote repository.
