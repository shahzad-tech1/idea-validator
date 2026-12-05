# Assignment requirement checklist

Sources: `C:\Users\progr\Downloads\PDF Project.pdf`,
`C:\Users\progr\Downloads\PDF Project_Guide.pdf`, and
`tasks/06-agents-and-ai.md`. The detailed T06 table is maintained at
`fine_tuning/T06_COMPLIANCE.md`.

| Category | Status | Evidence / remaining condition |
|---|---|---|
| T06/M3 orchestration | Partial | Local state-machine, retry, budget and trace components exist; live end-to-end acceptance is not evidenced. |
| T06/M8 debate and critic | Partial | Components/tests exist; genuine three-round evidence-backed demo is not evidenced. |
| T06/M9 scorer lanes and abstention | Partial | Schemas, rubrics and abstention tests exist; numeric model quality is unproven. |
| Rubrics | Partial | Approved combined rubric is present; per-dimension human cross-check remains. |
| 300 training examples | Provisional | 300 scorer draft rows exist; all 1,800 score targets are abstentions, so score-level coverage is not met. |
| 60 hand checks | Blocked | Zero genuine human training reviews are recorded. |
| Split independence | Partial | Exact mechanical overlap checks passed; human-checked test and semantic independence remain. |
| QLoRA | Provisional | Real 3-epoch QLoRA run completed on draft data; not official training evidence. |
| M10 | Partial | Real adapter loading and HTTP 200 `/score` captured; live container/deployment and hosted fallback remain unverified. |
| Evaluation | Blocked | Preliminary base/tuned contract results exist; human-grounded numeric accuracy and hosted comparison are unavailable. |
| M12 | Partial | Local guardrail implementation/tests exist; full deployed acceptance remains. |
| Submission evidence | Blocked | Report/package are prepared; current required screenshots and both signatures remain human actions. |

Count: 0/12 fully assignment-complete, 9/12 partial or provisional, and 3/12
blocked at an assignment-gate level. This is a checklist count, not a quality
score for the wider repository.
