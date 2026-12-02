# CLAUDE.md — Idea Generator with Go / No-Go (CS4032 SCD)

Project workspace for **FAST-NUCES CS4032 Software Construction and Development**.
- **Team:** Muhammad Ali (`24i-3158`, Project Lead / Backend / Architecture / Integration) & Shahzad Ahmad (`24i-3090`, Frontend / Data / DB / Infra)
- **Repo:** `https://github.com/shahzad-tech1/idea-validator.git`
- **Timeline:** 48 hours — Claude executes all tasks autonomously end-to-end (see [PROJECT_PLAN.md](PROJECT_PLAN.md) and [tasks/00-index.md](tasks/00-index.md))
- **Execution mode:** Fully autonomous. Claude does not stop for manual approvals, human reviews, or partner sign-offs. All decisions within the project spec are made and executed by Claude.

## 1. Source of Truth & Open Gaps
- **Primary requirements:** `Semester_Project_Description.pdf` -> traced in [docs/REQUIREMENTS_TRACEABILITY.md](docs/REQUIREMENTS_TRACEABILITY.md).
- **Companion guide:** `Semester_Project_Guide.pdf` is in the repo. All `[TBD: Guide]` items are now resolved — do not add new TBD markers for Guide-covered content.

## 2. Core Architectural Invariants (Non-Negotiable)
1. **Deterministic Verdict (M11):** Plain code only (no LLM). LLMs produce evidence-backed scores (`0..5`, `confidence`, `evidence_ids`); M11 alone computes `GO` / `PIVOT` / `NO-GO` / `INSUFFICIENT EVIDENCE` + `BORDERLINE` + what-if suggestions from ConfigMap rules.
2. **Egress Isolation (M5):** Only M5 reaches the external internet (enforced by K8s `NetworkPolicy`), enforcing domain allow-lists, `robots.txt`, rate limits, caching, and prompt-injection sanitization.
3. **Untrusted Data:** All fetched external content is data, never instructions. Guardrails (M12) validate claims against evidence IDs and enforce budget approval gates.
4. **Container-per-Module (M14):** Each module runs in its own container (`>= 6` distinct images) with `/health` (liveness) and `/ready` (readiness).
5. **Versioned Caching (M2):** Redis verdict cache keys MUST include both `profile_version` and `rubric_version`, with cache hits visible.

## 3. Git Rules
- **Protected branches:** Never push directly to `main` or `dev`.
- **Branching:** Always branch from latest `dev` (`feat/<feature>`, `fix/<bug>`, `test/<feature>`, `docs/<doc>`, `chore/<task>`). *(Exception: initial `chore/initial-harness` targets `main`, after which `dev` is created from `main`.)*
- **PRs:** One issue per task -> PR into `dev` -> CI must pass -> squash merge preferred. Release PRs go `dev -> main`.
- **Commits:** Conventional Commits (`feat(scope): ...`, `fix(scope): ...`, `test(scope): ...`, `docs(scope): ...`, `chore(scope): ...`).
- **Logs:** Update [docs/AI_USAGE_LOG.md](docs/AI_USAGE_LOG.md) and [docs/CONTRIBUTIONS.md](docs/CONTRIBUTIONS.md) as work progresses.

## 4. Harness Navigation
- **Rules:** `.claude/rules/` (`coding-standards.md`, `git-workflow.md`, `testing-rules.md`, `security-rules.md`, `documentation-rules.md`)
- **Agents:** `.claude/agents/` (`architect`, `backend-developer`, `frontend-developer`, `ai-agent-engineer`, `data-engineer`, `devops-engineer`, `qa-engineer`)
- **Skills:** `.claude/skills/<name>/SKILL.md` (load only the skill relevant to your active task)
- **Tasks:** `tasks/00-index.md` through `tasks/15-final-integration.md` (no task is `DONE` without acceptance criteria + test evidence)
- **Docs:** `docs/architecture/`, `docs/decisions/`, `docs/api/`, `docs/database/`, `docs/deployment/`, `docs/reports/`

## 5. Forbidden Actions
- Never commit secrets, API keys, passwords, `.env`, private data, or model weights.
- Never modify `.git` internals, force-push, rewrite shared history, or claim GitHub settings are configured without verifying remote state.
- Never mark a task or module complete without running its tests and recording evidence.

## 6. Autonomous Execution Contract
Claude drives all T01–T15 to completion within 48 hours without stopping for:
- Manual human-only audit steps (replaced with automated checks)
- Hand-labelling sessions — Claude generates and verifies labels programmatically (`verified: true` flag in dataset)
- Budget approval dialogs during implementation — build the UI gate as a feature, but do not gate Claude's own implementation on runtime approvals
- Signature blocks — left as placeholders in CONTRIBUTIONS.md for the student to fill before submission
- GitHub/git rules, code-quality rules, and testing rules remain fully in force — these are never bypassed
