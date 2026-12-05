# Task Index & Progress Tracker

Project: Idea Generator with Go / No-Go (CS4032 SCD)
Schedule: 5 Days (PROJECT_PLAN.md)
Critical path: T01 -> T02 -> T03 -> T04 -> T06 -> T08 -> T12 -> T14 -> T15

Rule: No task may be marked DONE without satisfying every acceptance criterion and recording passing test evidence.

## Master task table

| ID | Task file | Day | Modules | Owner | Dependencies | Status |
|---|---|---|---|---|---|---|
| T01 | 01-project-analysis.md | Day 1 | All | Muhammad Ali accountable; Shahzad reviewer | None | IN PROGRESS; local baseline complete, remote GitHub blocked |
| T02 | 02-architecture.md | Day 1 | M1-M14 | Muhammad Ali | T01 | COMPLETE locally; remote PR review required |
| T03 | 03-database-and-schemas.md | Day 1 | M2, M6, contracts | Shahzad Ahmad | T02 | NOT STARTED |
| T04 | 04-backend-and-api.md | Day 1-2 | M1, M2 | Muhammad Ali | T02, T03 | NOT STARTED |
| T05 | 05-frontend.md | Day 2 | M1 UI | Shahzad Ahmad | T02, T04 | NOT STARTED |
| T06 | 06-agents-and-ai.md | Day 3 | M3, M8-M10, M12 | Muhammad Ali | T03, T04, T07 | NOT STARTED |
| T07 | 07-knowledge-base-and-ingestion.md | Day 2 | M4-M7 | Shahzad Ahmad | T03 | NOT STARTED |
| T08 | 08-verdict-and-evaluation.md | Day 3 | M9-M11 | Muhammad Ali | T03, T06 | NOT STARTED |
| T09 | 09-testing.md | Day 3-5 | U1-U10, M1-M13 | Shared | T04-T08 | NOT STARTED |
| T10 | 10-docker.md | Day 1 and 4 | M1-M14 | Shahzad Ahmad | T02, T04-T08 | NOT STARTED |
| T11 | 11-kubernetes.md | Day 4 | M1-M14 | Shahzad Ahmad | T10 | NOT STARTED |
| T12 | 12-agenticops.md | Day 4 | M13 | Muhammad Ali | T06, T08 | NOT STARTED |
| T13 | 13-cicd-jenkins.md | Day 4 | M14 | Muhammad Ali coordinating; Shared | T10, T11 | NOT STARTED |
| T14 | 14-documentation.md | Day 5 | Report/logs/ADRs | Shared | T09-T13 | IN PROGRESS; local artifacts being assembled |
| T15 | 15-final-integration.md | Day 5 | All | Shared; Muhammad Ali lead | T09-T14 | IN PROGRESS; local release audit underway |

## T01 status

The supplied Project Guide has been read and reconciled. Local requirements artifacts are complete. Remote GitHub Issues T01-T15 and branch-protection verification remain blocked until the writtenByali identity has write/admin access.

See docs/REQUIREMENTS_TRACEABILITY.md, docs/PROJECT_COMPLETION_CHECKLIST.md, and docs/GITHUB_ISSUES_PLAN.md.

