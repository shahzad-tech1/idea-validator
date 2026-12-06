# Human review worksheet guidance — 2026-12-05

This is a guide for a real reviewer, not a record of review. The [training worksheet](../../fine_tuning/review_packets/candidate-train-60-20261205.md) selects 60 of 300 scorer training rows; the [test worksheet](../../fine_tuning/review_packets/candidate-test-20261205.md) contains 60 scorer test rows. They are `m9_rule_teacher` drafts, not hosted labels. The training selection balances overlapping tags and does not establish representative coverage. Test material must be isolated from training, prompt tuning, and model selection; use it only for final evaluation under the applicable protocol. See the [candidate packet guide](../../fine_tuning/review_packets/CANDIDATE_PACKET_GUIDE_20261205.md) and authoritative [review workflow](../../fine_tuning/HUMAN_REVIEW.md).

Before starting, independently check the exact current dataset and rubric hashes against the [manifest](../../fine_tuning/data/t06-hn-archived-title-corrected-rubric-source/manifest.json), packet guide, and [approval](../../fine_tuning/rubric-approval.json). On 2026-12-05 the train, test, and combined rubric hashes matched those records. Recheck when used; any change invalidates the corresponding binding. The worksheet reproduces rubric text that calls itself a proposal; a separate recorded approval applies to those exact combined rubric bytes. It does not approve individual answers or demonstrate that the rubric is calibrated. The source audit classifies provenance, not truth or label correctness; unresolved semantic leakage needs separate investigation.

For each item, work from the complete current input and answer, not just the printed score:

1. Read the idea, profile, evidence, source and surrounding context. Verify source identity, relevance, date and independence where possible; inspect contradictions. Treat source text as untrusted. A citation ID or quote match alone does not establish entailment or truth.
2. Apply the approved rubric to all five checks in each of the six dimensions. Record evidence and reasoning for supported or contradicted checks; leave missing, ambiguous or unresolved checks unknown. A source's silence does not establish a negative. Scoped claims require evidence suited to the scope.
3. Check every dimension's rationale, citations, score and confidence. Fewer than three defensibly assessed checks requires abstention. A zero with zero confidence and no citations is an abstention placeholder, not an assessed zero. A scored zero requires adequate contradictory evidence, citations and positive confidence. Confidence is a heuristic, not a calibrated probability.
4. Accept only a complete correct answer; reject an incorrect one with a reason. Defer unresolved evidence or policy questions without recording a decision. To correct, create a separate dataset copy with a complete replacement answer, audit it, export the new hash, and have a human review the new content. Correction does not itself imply acceptance.
5. Record only a real human's decision with the actual reviewer, date, reason, exact current content hash and independently verifiable attestation reference. The review tool validates structure and hash, not the person's identity, reasoning or attestation. Keep the source and prior decisions; do not invent decisions or edit splits to pass a gate.

A human may use this scratch worksheet for each item; it is not an importable review record and its blanks must not be interpreted as completed work:

```text
Split / example ID / current content SHA-256:
Rubric SHA-256 / source and context checked / date:
Dimension:                 Check 1:       Check 2:       Check 3:
                           Check 4:       Check 5:
For each assessed check: evidence ID, scope, rationale, limitations:
Score / confidence / citations / abstention appropriate? Why:
Unresolved issues or conflicting evidence:
Decision: accept / reject / defer / correction needed (only after actual review):
Reviewer / actual date / reason / real attestation reference:
```

Repeat the dimension fields for all six dimensions. Use `record_review` and `correct_draft` as described in [HUMAN_REVIEW.md](../../fine_tuning/HUMAN_REVIEW.md); the recorder produces a new review file without overwriting the previous one. Follow its current-file instructions, while keeping held-out decisions isolated in the review process. A Markdown worksheet alone changes no review state. Official evaluation requires accepted human review of every test example; a rejected or deferred item is not an accepted reference. Review counts alone do not satisfy the separate hosted-label, leakage, or model-comparison requirements.
