# Reports & Final Submission Checklist

Per `Semester_Project_Description.pdf` Section 6 (Submit via GCR):

## 1. PDF Report (<= 10 pages, excluding screenshots)
Required sections:
1. Summary and changes from baseline architecture
2. Modules and architecture figure
3. Verdict design (gates, weights, thresholds, rubrics, tuning results with before/after confusion matrix, one worked example)
4. Knowledge base (sources, `>= 1,500` card counts, retrieval results on `>= 20` queries)
5. Fine-tuning (data `>= 300` / `>= 60` hand-checked, settings, base vs. fine-tuned vs. hosted comparison table, one case where fine-tuning did not help)
6. AgenticOps results (traces, budgets, eval harness, drift report)
7. Platform (GitHub Actions + Jenkins pipeline, K8s design, how requests/limits were measured)
8. Known limits and next steps

## 2. Required Screenshots (with one-line captions)
- [ ] Protected `main` and a pull request with required checks
- [ ] The intentional merge-conflict pull request (resolved)
- [ ] A green and a failing GitHub Actions run
- [ ] A green and a failing Jenkins run
- [ ] All Kubernetes pods running
- [ ] A Kubernetes rollout and a rollback
- [ ] The `NetworkPolicy` egress isolation test
- [ ] Interface: profile, Discover results, verdict card, challenge, what-if version 2, `INSUFFICIENT EVIDENCE`
- [ ] AgenticOps: trace, dashboard, and drift report
- [ ] RAG retrieval result and fine-tuning comparison
