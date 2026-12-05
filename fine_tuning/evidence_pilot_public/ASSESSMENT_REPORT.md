# Offline representative pilot assessment

Run `python -m fine_tuning.evidence_pilot_public.assessment_report fine_tuning/evidence_pilot_public/representative-assessment.json` for JSON on stdout. To save a new report, add `--output PATH`; the tool refuses to overwrite an existing file. It reads local files only and makes no provider calls. The included manifest contains the one attempted representative OpenAPI demand case; it is not a representative sample of market outcomes or model performance. The saved report is a snapshot. Its request has no recorded response, so JSON validity, citation and quote quality, semantic accuracy, abstention, and score coverage cannot yet be measured for that case. The reservation remains uncertain; this report does not authorize a retry.

For further cases, create a JSON manifest with `cases`, each with a unique `id`, `dimension`, `request`, and `response` path relative to the manifest. Paths identify saved dimension-journal request and response files. Optional `review` points to a JSON review:

```json
{
  "response_sha256": "SHA-256 of the exact response file bytes",
  "reviewer": "reviewer name or identifier",
  "checks": {
    "check_1": {"status": "unknown", "reason": "Explain the evidence and correction."}
  }
}
```

Each reviewed check must have a status (`supported`, `contradicted`, or `unknown`) and a reason; partial reviews remain partial. Record all five checks for reviewed coverage. A stale response hash is rejected. The report retains original judgments alongside review decisions and counts status corrections; it does not create training labels or alter journals. The reviewer must assess whether the cited evidence actually supports or contradicts each check, including scoped negative claims and whether unknown is appropriate. A quote match only means the exact string occurs in the provided excerpt; it does not verify archived source bytes, context, truth, or entailment. Check-level citations are counted only when explicitly present; old dimension-level citations are flagged as unassessable at check level. Quote coverage includes only checks with a quote field and excludes empty quotes for unknown checks.

Provisional score coverage counts supported and contradicted checks as assessed; fewer than three gives abstention, while three or more is only score eligibility under the proposed policy. It is not a score, confidence, human approval, or proof of a valid response. Mechanical issues and semantic review findings are reported for inspection, not converted into automatic semantic failures. Counts are observed checks and cases, not population estimates. Missing responses, malformed answers and incomplete checks have unavailable coverage; no missing observation is treated as an abstention. Existing archived evidence and prior assessments are described in `SIX_DIMENSION_ASSESSMENT.md` and `REPRESENTATIVE_GPT_OSS_PILOT.md`.

## Bose manifest pilot

Run `python -m fine_tuning.evidence_pilot_public.assessment_report fine_tuning/evidence_pilot_public/bose-manifest-assessment.json` to recompute metrics as journal files appear. The manifest lists all six dimensions. Missing request files are counted as not requested; a request without a response is counted separately, and an orphan response is flagged. These are file observations, not conclusions about provider or billing state. The saved `bose-manifest-assessment-report.json` is a snapshot, not automatically updated. Use a new `--output` path for a fresh snapshot.

`bose-manifest-agent-findings.json` is bound to the exact raw response hash and records provisional agent observations for checks 1 and 5. They are not human reviews or applied corrections, and do not change original coverage. The check 1 title quote matches the supplied excerpt mechanically but does not itself support the asserted problem; the creator's separate comment can support that check. Check 5's development effort may support commitment under a qualified reading. These semantic findings are reviewable; one semantic issue does not automatically stop the pilot. Mechanical, provider and journal constraints remain independently applicable. The report makes no model calls and does not authorize or initiate further requests.
