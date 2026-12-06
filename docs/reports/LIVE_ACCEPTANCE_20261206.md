# Local application acceptance — 6 December 2026

Base: dev merge 1dc2a59. Worktree: D:/SCD_Work/live-acceptance.

Real Chrome browser tests used local HTTP services for M1, M3, M6, M7, M8,
M9, M11, M12 and M13, Vite, the committed KB and disposable SQLite databases.
No HTTP routes were mocked in the new acceptance tests. The restart test
overrides only frontend runtime API configuration to select its own gateway.

Eight browser tests passed across desktop and mobile:

- Registration, profile save/reload, sign-out and sign-in.
- Discover with source-linked results, Validate clarification and resume.
- Saved ideas, comparison, What-If version 2 and Challenge version 3.
- Version persistence after page reload.
- Saved What-If version survives an actual gateway process restart.
- Declining the scouting budget gate ends with status declined.

The browser exposed a frontend defect: declined runs were rendered as failed.
WorkflowPanel now preserves the declined terminal status; unit and browser
assertions verify it.

Commands:

    npx playwright test --config playwright.config.ts
    npm run test -- --run
    npm run lint
    npm run typecheck
    npm run build
    python -m ruff check .
    git diff --check

Frontend: 40 unit tests passed; lint, type checking and production build passed.
Ruff and diff checks passed. Browser result JSON, screenshots and local test
databases are under D:/SCD_Work/tmp/live-acceptance. Raw traces/databases may
contain disposable test authentication data and are not committed.

Limits: this establishes local browser/process acceptance. Kubernetes
deployment, Jenkins/registry operations, approved M4/M5 external scouting,
paid-model inference, and full AgenticOps dashboard acceptance were not tested.
Scouting approval would permit external requests beyond the earlier bounded
provider check; it remains a separate acceptance item. No existing Docker,
Minikube, Jenkins, registry, backups or credentials were used or changed.
