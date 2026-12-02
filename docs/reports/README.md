# Reports and submission evidence

The canonical report source is [PROJECT_REPORT.md](../submission/PROJECT_REPORT.md)
and the generated report is [PROJECT_REPORT.pdf](../submission/PROJECT_REPORT.pdf).
The PDF is limited to ten pages; screenshots are an external appendix and are not
counted in that limit.

## Local evidence reports

- [T09 testing](T09_TEST_REPORT.md)
- [T10 containerization](T10_DOCKER_REPORT.md)
- [T11 Kubernetes](T11_KUBERNETES_REPORT.md)
- [T12 AgenticOps](T12_AGENTICOPS_REPORT.md)
- [T13 CI/CD](T13_CICD_REPORT.md)
- [T15 final integration](T15_FINAL_INTEGRATION.md)

Evidence labels: **LOCAL VERIFIED** is reproduced in this checkout;
**FIXTURE-BASED** uses deterministic synthetic data; **PENDING EXTERNAL EVIDENCE**
requires hosted GitHub/Jenkins, Docker, or Kubernetes access.

## Screenshot appendix inventory

No screenshots are fabricated. Each item has a one-line caption and remains
pending until captured from the named external system or the running UI.

| ID | One-line caption | Status |
|---|---|---|
| S01 | Protected `main` and a pull request show required checks. | PENDING EXTERNAL EVIDENCE |
| S02 | The intentional merge-conflict pull request is resolved. | PENDING EXTERNAL EVIDENCE |
| S03 | GitHub Actions completes a green run. | PENDING EXTERNAL EVIDENCE |
| S04 | GitHub Actions displays a failing run and diagnostic log. | PENDING EXTERNAL EVIDENCE |
| S05 | Jenkins completes a green delivery run. | PENDING EXTERNAL EVIDENCE |
| S06 | Jenkins displays a failing delivery run and rollback decision. | PENDING EXTERNAL EVIDENCE |
| S07 | Kubernetes shows all required pods running. | PENDING EXTERNAL EVIDENCE |
| S08 | Kubernetes shows a successful rollout. | PENDING EXTERNAL EVIDENCE |
| S09 | Kubernetes shows a rollback to the previous revision. | PENDING EXTERNAL EVIDENCE |
| S10 | NetworkPolicy denies non-M5 egress and permits M5 egress. | PENDING EXTERNAL EVIDENCE |
| S11 | The profile interface displays saved student constraints. | PENDING EXTERNAL EVIDENCE |
| S12 | Discover displays progress and retrieved evidence. | PENDING EXTERNAL EVIDENCE |
| S13 | The verdict card displays scores, gates, and the decision. | PENDING EXTERNAL EVIDENCE |
| S14 | Challenge displays an evidence-backed objection result. | PENDING EXTERNAL EVIDENCE |
| S15 | What-if version 2 displays a changed assumption and verdict. | PENDING EXTERNAL EVIDENCE |
| S16 | The UI displays `INSUFFICIENT EVIDENCE` for an abstaining case. | PENDING EXTERNAL EVIDENCE |
| S17 | AgenticOps displays a persisted trace. | PENDING EXTERNAL EVIDENCE |
| S18 | AgenticOps dashboard displays aggregate run metrics. | PENDING EXTERNAL EVIDENCE |
| S19 | AgenticOps displays a drift report. | PENDING EXTERNAL EVIDENCE |
| S20 | RAG retrieval displays citations for a query. | PENDING EXTERNAL EVIDENCE |
| S21 | Fine-tuning comparison displays base and adapted model results. | PENDING EXTERNAL EVIDENCE |

Missing screenshots, signatures, live cluster measurements, hosted CI/CD runs,
and genuine external-source/training datasets are submission blockers and are
listed as limitations rather than inferred from local fixtures.
