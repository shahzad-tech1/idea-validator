# Task Index & Progress Tracker

**Project:** Idea Generator with Go / No-Go (CS4032 SCD)
**Schedule:** 5 Days (`PROJECT_PLAN.md`)
**Critical Path:** `T01 -> T02 -> T03 -> T04 -> T06 -> T08 -> T10 -> T11 -> T15`

> **Rule:** No task may be marked `DONE` without satisfying every acceptance criterion and recording passing test evidence.
> **Open Blocker Notice:** `Semester_Project_Guide.pdf` (Sections 2–3 endpoints/schemas, Section 10 tuning, Section 11 templates) is missing from the repository. `T01` must either ingest it once supplied or document explicit baseline assumptions with user approval.

## Master Task Table

| ID | Task File | Day | Modules | Assigned Student | Responsible Agent | Dependencies | Status |
|---|---|---|---|---|---|---|---|
| T01 | [01-project-analysis.md](file:///D:/SCD_Project/tasks/01-project-analysis.md) | Day 1 | All (U1–U10, M1–M14) | Shared (Ali coord.) | `architect` | None | `NOT STARTED` *(Guide PDF pending)* |
| T02 | [02-architecture.md](file:///D:/SCD_Project/tasks/02-architecture.md) | Day 1 | M1–M14 | Muhammad Ali | `architect` | T01 | `NOT STARTED` |
| T03 | [03-database-and-schemas.md](file:///D:/SCD_Project/tasks/03-database-and-schemas.md) | Day 1 | M2, M6, Contracts | Shahzad Ahmad | `data-engineer` | T02 | `NOT STARTED` |
| T04 | [04-backend-and-api.md](file:///D:/SCD_Project/tasks/04-backend-and-api.md) | Day 1–2 | M1 (API), M2 (Backend) | Muhammad Ali | `backend-developer` | T02, T03 | `NOT STARTED` |
| T05 | [05-frontend.md](file:///D:/SCD_Project/tasks/05-frontend.md) | Day 2 | M1 (Web UI) | Shahzad Ahmad | `frontend-developer` | T02, T04 (contracts) | `NOT STARTED` |
| T06 | [06-agents-and-ai.md](file:///D:/SCD_Project/tasks/06-agents-and-ai.md) | Day 3 | M3, M8, M9, M10, M10t, M12 | Muhammad Ali | `ai-agent-engineer` | T03, T04, T07 | `NOT STARTED` |
| T07 | [07-knowledge-base-and-ingestion.md](file:///D:/SCD_Project/tasks/07-knowledge-base-and-ingestion.md) | Day 2 | M4, M5, M6, M6i, M7 | Shahzad Ahmad | `data-engineer` | T03 | `NOT STARTED` |
| T08 | [08-verdict-and-evaluation.md](file:///D:/SCD_Project/tasks/08-verdict-and-evaluation.md) | Day 3 | M11, M9/M10t Eval | Muhammad Ali | `backend-developer` | T03, T06 | `NOT STARTED` |
| T09 | [09-testing.md](file:///D:/SCD_Project/tasks/09-testing.md) | Day 3–5 | U1–U10, M1–M13 | Shared | `qa-engineer` | T04–T08 | `NOT STARTED` |
| T10 | [10-docker.md](file:///D:/SCD_Project/tasks/10-docker.md) | Day 1 & 4 | M1–M14 | Shahzad Ahmad | `devops-engineer` | T02 (skeleton), T04–T08 | `NOT STARTED` |
| T11 | [11-kubernetes.md](file:///D:/SCD_Project/tasks/11-kubernetes.md) | Day 4 | M1–M14, M5 NetworkPolicy | Shahzad Ahmad | `devops-engineer` | T10 | `NOT STARTED` |
| T12 | [12-agenticops.md](file:///D:/SCD_Project/tasks/12-agenticops.md) | Day 4 | M13 | Muhammad Ali | `ai-agent-engineer` | T06, T08 | `NOT STARTED` |
| T13 | [13-cicd-jenkins.md](file:///D:/SCD_Project/tasks/13-cicd-jenkins.md) | Day 4 | M14 (GH Actions, Jenkins) | Muhammad Ali (coord.) / Shared | `devops-engineer` | T10, T11 | `NOT STARTED` |
| T14 | [14-documentation.md](file:///D:/SCD_Project/tasks/14-documentation.md) | Day 5 | Report, Logs, ADRs, Screenshots | Shared | `architect` | T09–T13 | `NOT STARTED` |
| T15 | [15-final-integration.md](file:///D:/SCD_Project/tasks/15-final-integration.md) | Day 5 | All (E2E, Release PR) | Shared (Ali lead) | `qa-engineer` | T09–T14 | `NOT STARTED` |

## Dependency Flow
```
T01 -> T02 -> T03 -> T04 -> T06 -> T08 -> T12 -> T14 -> T15
               |      |      ^             ^
               |      v      |             |
               +---> T07 ----+             |
               |      |                    |
               +---> T05 -----------------> T09 -> T15
                                            ^
                      T10 -> T11 -> T13 ----+
```
