# Current submission status — 2026-12-06

## Verified in this continuation

- Word report and Word-exported PDF generated as `FINAL_PROJECT_REPORT.docx` and `.pdf`.
- Ten-page main report plus authentic screenshot appendix; final page inspection recorded in `render-inspection/page-audit.json` locally.
- 573 Python tests passed, 1 optional embedding test skipped, 1 dependency deprecation warning. JUnit XML is included.
- 34 frontend tests passed; frontend lint, typecheck and build passed. Ruff and Mypy passed (41 importable service files).
- Real website Discover returned Stack Overflow and Hacker News citations. Fresh six-domain observations are saved and explicitly unlabelled.
- Real M3 events reached M13; sample trace/dashboard saved. Unmeasured timing and missing evaluations are labelled accordingly in the UI.
- Preserved QLoRA adapter served a genuine HTTP 200 over localhost with six abstentions in 96.11 seconds. A website Validate run through M10 completed with INSUFFICIENT EVIDENCE; no numeric-quality claim follows.
- Full Minikube, focused recovery and Jenkins backups passed gzip verification; recovery extraction succeeded. Backups are outside this package.
- Original project/model/training data and volumes preserved. No paid model requests or retraining performed.

## Explicit remaining requirements

- Kubernetes CA replacement, exposed-certificate invalidation, new namespace-scoped Jenkins credential and secure deployment acceptance remain unexecuted. Jenkins and Minikube are stopped.
- Mandatory 300 hosted-labelled training examples, 60 genuine training reviews and human-grounded numeric base/tuned/hosted comparison are incomplete.
- Retrieval review agreement is 95%, kappa 0.896907; one disagreement unresolved. Shahzad confirmed an assisted draft, so it is not blinded independent review. Correct fixed-denominator P@5/P@10 and conditional precision are reported separately.
- The six-query real evaluation does not satisfy the mandatory twenty-query human-labelled evaluation. Unsupported-query false positives remain.
- Final protected integration requires one other-student review. No approval or signature has been generated. No main release is claimed.
- Branch protections require one review but currently report no required-status-check contexts; administrators must reconcile that assignment gate.
- Native terminal capture was unavailable. No artificial replacement images were made. Historical GitHub screenshots are labelled with their original commit/run.
- Default Docker M10 lacks mounted weights; verified GPU serving was a separate local host process, stopped after verification. The optional overlay documents this route.

See `ASSIGNMENT_COMPLIANCE.md`, screenshot indexes, actual observation JSON,
test-results.xml and reproduction instructions for the evidence and limits.
Final continuation commit/PR/CI metadata is recorded separately after push;
historical PR34 success is not substituted for new-branch CI.

## Preserved T06 handoff — historical 2026-12-05

## Outcome

The strongest honest submission state is preserved and packaged. The existing
provisional adapter was not overwritten, and no retraining was started because
the bounded evidence review found no defensible numeric target meeting the
approved three-check threshold. The working structured-output result and M10
HTTP 200 evidence remain intact.

## Completed and measured

- Branch: `feat/t06-reviewable-data`; remote: `origin` at
  `https://github.com/shahzad-tech1/idea-validator.git`.
- Provisional QLoRA: Qwen2.5-1.5B-Instruct, 3 epochs, 90 optimizer steps,
  513.92 seconds; adapter and epoch snapshots are under
  `models/artifacts/provisional-qlora-20261205/`.
- Matching 1,024-token held-out contract evaluation on 60 unreviewed rows:
  base 0/60 valid JSON/ScoreResponse, tuned 60/60 valid JSON/ScoreResponse.
- Tuned output: 360/360 dimensions abstained, zero positive-confidence
  dimensions and zero cited evidence IDs. Numeric MAE, within-one accuracy and
  evidence quality are N/A because the references contain zero assessed
  dimensions. The tuned mean latency was 24,318.72 ms; base was 14,450.14 ms.
- M10: real local adapter request returned HTTP 200 with six valid abstaining
  dimension objects. The request had no evidence, so it is not a numeric-score
  demonstration. Raw request/response is preserved in `endpoint-response.json`.
- Evidence improvement: two conditional pilot candidates were reviewed and
  rejected as insufficient under the rubric; no changed targets were trained.
- Hosted journal: six complete full-run drafts plus one incomplete response;
  three inherited pilot drafts are also preserved, for nine recovered hosted
  drafts total. All are unreviewed; genuine human reviews recorded: 0.
- Tests: `python -m pytest -q` → **443 passed, 1 warning, 42.75s**.
- Targeted Ruff check on the touched T06/M10 Python surface → **passed**.
  A repository-wide `ruff check .` was also run and failed on 1,190 existing
  findings, including temporary/cache files and pre-existing tests; those were
  not mass-rewritten because they are outside this finalization scope.
- Submission audit: **passed**, 2 PDF pages, 8 report sections and 21 caption
  rows. This structural audit does not prove screenshots or signatures.

## Requirement status

The detailed checklist is in `ASSIGNMENT_CHECKLIST.md` and
`fine_tuning/T06_COMPLIANCE.md`: 0/12 categories are fully assignment-complete,
9/12 are partial or provisional, and 3/12 are blocked at an assignment-gate
level. This count is transparent and does not turn fixture or draft evidence
into completion claims.

## Preserved artifacts

- Adapter: `models/artifacts/provisional-qlora-20261205/adapter/`
- Run metadata/logs/checkpoints/evaluations: same artifact directory
- Package: `docs/submission/final/`
- Report source/PDF: `docs/submission/PROJECT_REPORT.md` and
  `docs/submission/PROJECT_REPORT.pdf`
- Artifact hashes and exclusions: `ARTIFACT_MANIFEST.md`
- Hosted journal: `fine_tuning/gpt-oss-full-journal/`
- Human-review worksheets (not reviews): `fine_tuning/review_packets/`

Model weights, base-model files, virtual environments, caches, secrets and raw
hosted journals are not added to the Git submission package.

## Remaining actions requiring the user or external systems

1. Complete genuine human review and correction of the worksheets, including
   reviewer identity, source checks, attestations and signatures.
2. Obtain sufficient legitimate hosted labels and a balanced numeric dataset;
   then retrain only after the documented gate is satisfied.
3. Capture the required live GitHub/CI, Jenkins, Kubernetes, NetworkPolicy,
   UI, retrieval, AgenticOps and comparison screenshots.
4. Verify live deployment/container/fallback evidence and, if available, run
   the official human-grounded base/tuned/hosted comparison.
5. Have both students check and sign the contribution table, then submit the
   report and package through GCR.

## Git hand-off

The targeted finalization package was reviewed and pushed as:

- Finalization commit: **`6260283`** (`docs(submission): prepare final T06 handoff`)
- Push: **successful** to `origin/feat/t06-reviewable-data` at
  `https://github.com/shahzad-tech1/idea-validator.git`
- A later status-only correction, if needed, must be recorded as a separate
  commit; the package commit above is the verified hand-off commit.
