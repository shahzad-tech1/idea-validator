# AI Usage Log

> **Requirement (Description Sec. 1.3 & Sec. 6):** Keep an AI-usage log of what AI wrote, what you changed, and why.
> **Note:** `[TBD: Align exact column format with Semester_Project_Guide.pdf Section 11 once provided.]`

| Date | Student | Tool / Model | Module / File(s) | What AI Generated | What Student Changed & Why |
|---|---|---|---|---|---|
| 2026-12-01 | Muhammad Ali / Shahzad Ahmad | Claude Code / Antigravity | Project Harness (`CLAUDE.md`, `.claude/`, `tasks/`, `docs/`) | Initial project harness, traceability matrix, agent/skill/rule definitions, task plan | Reviewed against `Semester_Project_Description.pdf`; flagged missing `Semester_Project_Guide.pdf` items as TBD |
| 2026-12-02 | Muhammad Ali | Claude Code / Sonnet 4.6 | `services/shared/schemas.py`, `services/m11_verdict/engine.py`, `services/m11_verdict/config.py`, `tests/unit/test_verdict_engine.py` | Full shared Pydantic schema package; deterministic M11 verdict engine with hard gates, confidence formula, sensitivity/BORDERLINE, what-if solver; 29-test exhaustive unit suite including Sec 5.4 worked example | Verified all 29 tests pass; confidence formula updated to count unique evidence IDs per spec |
