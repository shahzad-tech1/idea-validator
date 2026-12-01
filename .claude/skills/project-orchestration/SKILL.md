---
name: project-orchestration
description: Coordinate 5-day multi-agent execution, task ownership, branch hygiene, and acceptance verification for CS4032 Idea Validator.
---

# Project Orchestration Skill

## When to Use
- Planning daily sprints across Muhammad Ali (24i-3158) and Shahzad Ahmad (24i-3090).
- Assigning tasks from `tasks/00-index.md`, auditing dependencies, or verifying `DONE` gates.

## Workflow
1. Check `tasks/00-index.md` for dependency readiness and critical-path blockers (`T01->T02->T03->T04->T06->T08->T10->T11->T15`).
2. Confirm no two active tasks claim overlapping file ownership.
3. Ensure each task starts on a fresh branch from `dev` linked to a GitHub Issue.
4. Before moving a task to `DONE`, verify:
   - Acceptance criteria satisfied
   - Required tests executed and passing after final edit
   - `docs/AI_USAGE_LOG.md` updated if AI assisted
   - Docs (`docs/api/`, `docs/database/`, `docs/architecture/`) still match code.

## Quick Commands
- `git checkout dev && git pull origin dev && git checkout -b <type>/<name>`
- `git log --oneline -n 20` (cross-check against `docs/CONTRIBUTIONS.md`)
