# AI Usage Log

> **Requirement (Description Sec. 1.3 & Guide Sec. 11.2):** Keep a log of what AI wrote, what you changed, and why.
> Template columns: Date | Tool | What you asked for | What you changed | Why

| Date | Tool | What you asked for | What you changed | Why |
|---|---|---|---|---|
| 2026-12-01 | Claude Code (Sonnet 4.6) | Generate initial project harness — CLAUDE.md, .claude/ agents/skills/rules, tasks/, docs/ skeleton | Reviewed every file against Semester_Project_Description.pdf; flagged Guide PDF items as TBD | Establish a consistent, enforced project structure before coding begins |
| 2026-12-02 | Claude Code (Sonnet 4.6) | Reconcile harness against Semester_Project_Guide.pdf — fix health endpoints, DB schema, API contracts, ADR format, AI log format | Corrected /healthz→/health, /readyz→/ready throughout; rewrote docs/database/README.md to match Guide Fig 1; rewrote docs/api/README.md with all Guide Sec 3 endpoints; reformatted all 3 ADRs to Guide Sec 11.1 template; updated AI log and contribution table to Guide Sec 11.2 format; resolved all [TBD: Guide] markers | Guide PDF provided; all spec gaps now closed |
