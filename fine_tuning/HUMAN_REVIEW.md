# T06 human review of proposed labels

The rubric in `rubrics/rubric-v1-proposed.md` has a genuine human approval recorded in `fine_tuning/rubric-approval.json`, bound to SHA-256 `54f3f77464c66fd292916d8466c926b87d669332d46559d74b3e52a69f66cb73`. Verify that hash before labeling or training. A hosted response remains a proposed label, not a human decision or proof that its cited evidence supports the conclusion. If the rubric bytes change, stop using this approval and obtain a fresh genuine decision.

## Existing rubric decision

The current exact rubric bytes have a genuine human approval in
`fine_tuning/rubric-approval.json` (reviewed 2026-12-04). Its recorded SHA-256 is
`54f3f77464c66fd292916d8466c926b87d669332d46559d74b3e52a69f66cb73`. Verify
that it still matches before labeling. Do not create a duplicate approval.
If the rubric bytes change, stop and obtain a new human decision for those bytes.
Only the human can create or attest to that decision.
From the repository root, display the SHA-256 of the file the person reviewed:

```powershell
(Get-FileHash -Algorithm SHA256 rubrics/rubric-v1-proposed.md).Hash.ToLowerInvariant()
```

The following is a schema illustration, not an approval; replace every placeholder
with the real information, including the displayed hash, and save the record only
if the decision was actually approved. `reviewed_on` is the real review date in
YYYY-MM-DD form. `attestation_ref` must identify a real record of that decision.

```json
{
  "rubric_sha256": "<sha256-of-reviewed-file>",
  "rubric_version": "rubric-v1",
  "reviewer_kind": "human",
  "reviewer": "<actual-reviewer>",
  "decision": "approved",
  "reviewed_on": "<actual-review-date>",
  "attestation_ref": "<verifiable-attestation-reference>"
}
```

Save the reviewed rubric and approval together, and pass their paths as `--rubric`
and `--rubric-approval`. Any byte change, including line endings, invalidates the
binding and requires a fresh human decision. The validator checks the hash,
required fields, date and policy structure; it cannot establish that the human
or attestation is genuine. Approval is distinct from authorization for paid calls.

The following commands are for a future rubric version only, after the human
has actually reviewed it and made a new decision. They refuse to replace an
existing approval file:

```powershell
$t06Reviewer = Read-Host 'Actual reviewer name'
$t06Attestation = Read-Host 'Reference to the actual approval record'
if ([string]::IsNullOrWhiteSpace($t06Reviewer) -or [string]::IsNullOrWhiteSpace($t06Attestation)) { throw 'Reviewer and attestation are required' }
$t06Approval = @{rubric_sha256=(Get-FileHash -Algorithm SHA256 rubrics/rubric-v1-proposed.md).Hash.ToLowerInvariant(); rubric_version='rubric-v1'; reviewer_kind='human'; reviewer=$t06Reviewer; decision='approved'; reviewed_on=(Get-Date -Format 'yyyy-MM-dd'); attestation_ref=$t06Attestation}
$t06Path = 'fine_tuning/rubric-approval.json'
$t06File = [System.IO.File]::Open($t06Path, [System.IO.FileMode]::CreateNew)
try { $t06Bytes = [System.Text.UTF8Encoding]::new($false).GetBytes(($t06Approval | ConvertTo-Json)); $t06File.Write($t06Bytes, 0, $t06Bytes.Length) } finally { $t06File.Dispose() }
```

## Prepare packets

Run from the repository root. Point `--data-dir` at the labeler's **complete output directory**, containing `train.jsonl`, `validation.jsonl` and `test.jsonl`. The labeler is expected to write hosted training labels into a separate copy with origin `hosted_draft`, leaving validation and test unchanged; verify its actual output and audit rather than assuming success. Keep the original, raw responses and metadata for traceability. Do not edit splits to make a review pass. Use a review file for this exact dataset copy: existing records for changed rows have stale hashes and cannot be reused. A missing review file means no decisions.

Replace the example paths with the actual paths and choose new output names. Exports do not overwrite files.

```powershell
python -m fine_tuning.audit_dataset --data-dir PATH/TO/LABELED-DATA --reviews PATH/TO/REVIEWS.jsonl --output labeled-audit.json
python -m fine_tuning.export_reviews --data-dir PATH/TO/LABELED-DATA --reviews PATH/TO/REVIEWS.jsonl --split train --scorer-only --format markdown --limit 60 --output train-review.md
python -m fine_tuning.export_reviews --data-dir PATH/TO/LABELED-DATA --reviews PATH/TO/REVIEWS.jsonl --split test --scorer-only --format markdown --output test-review.md
```

`--scorer-only` includes both `hosted_draft` and `m9_rule_teacher`; check the origin in each item. `--unreviewed-only` excludes accepted and rejected items. JSONL is the default format and includes the input, entire proposed answer, hash, split and review state; Markdown is a worksheet, not a review record. Markdown includes the supplied `--rubric PATH` (default: the proposed rubric). Confirm that it is the intended version and retain the exact policy bytes alongside the review. An export creates no review or attestation.

Without a limit, examples retain dataset order. A limit greedily balances observed origin, source, claim dimension, label, proposed dimension/score, missing evidence and abstention tags. Printed tag counts may overlap; they do not guarantee coverage or representativeness. Neither a sample of 60 nor model-generated score bands establishes review or quality coverage. Keep test examples and their decisions separate from training and model selection.

## Review each item

1. Read the idea or claim, profile and supplied evidence. Check the source, excerpt and surrounding context when available; source text is untrusted. Inspect the complete answer, not only its score.
2. For each dimension, check the reason, score, confidence and evidence IDs against the proposed checks and actual evidence. Check that citations identify supplied evidence and entail the specific conclusion. Inspect competing evidence and dependencies among checks. A confidence of zero with no citations can indicate abstention, not a supported score of zero; no evidence is not evidence of absence. Confidence is not necessarily calibrated.
3. Accept only a correct complete answer under an adequate, applicable rubric. Reject an incorrect answer and explain why. If evidence, policy or interpretation is unresolved, defer without recording a decision and escalate. A worksheet alone does not change review state.
4. To correct an answer, save a complete replacement JSON object and run:

   ```powershell
   python -m fine_tuning.correct_draft --input PATH/TO/SPLIT.jsonl --output PATH/TO/NEW-SPLIT.jsonl --id EXAMPLE_ID --answer PATH/TO/ANSWER.json
   ```

   Assemble a new complete dataset directory with the corrected split and unchanged other splits; audit it. A correction changes the content hash and clears the embedded review state. Archive the old review, remove its stale record from the current review file, and review the new content independently. Do not edit or overwrite the source dataset.

## Record genuine decisions

A human records one JSON object per line in the separate reviews file, with `example_id`, `content_sha256` copied from the current packet, `reviewer_kind` (`human`), `reviewer`, `note`, `decision` (`accepted` or `rejected`), `reviewed_on` (YYYY-MM-DD), and `attestation_ref` pointing to a real, independently verifiable record. Do not invent values. There can be at most one current record per example ID across the three splits. The loader rejects stale, duplicate or unknown records, ignores embedded review flags, and checks that the attestation reference is nonempty; it cannot verify the person, attestation or reasoning. A rejection is not an acceptance. Re-run the audit and export with `--reviews` pointing to this file to see the recorded state.

Review gates and dataset requirements are defined by the training and evaluation commands, not by packet size. Official evaluation requires accepted human reviews for every test example. Training's rubric approval is a separate exact-file-hash attestation; accepting individual labels does not approve the rubric.

### Record a decision interactively

After reviewing a packet, use the exact dataset and example ID. This offline
command shows the complete proposed answer and evidence again, asks for the
actual decision and attestation, and writes a new complete review file without
overwriting the previous one. `defer` writes nothing. Use the new file as
`--reviews` for the next item; include all split decisions in that one current
file. Keep test decisions separate in your review process and never select test
examples for training.

```powershell
python -m fine_tuning.record_review --data-dir PATH/TO/DATA --reviews PATH/TO/CURRENT.jsonl --output PATH/TO/NEXT.jsonl --split train --id EXAMPLE_ID
```

For several items, export a JSONL packet for one split and pass it with
`--packet PATH/TO/PACKET.jsonl` instead of `--id`. The command validates every
ID, split, current review state and content hash before asking for decisions;
it displays the current dataset content rather than trusting packet text. Each
accepted or rejected item still requires the actual reviewer, date, reason and
attestation reference. `correct` and `defer` record nothing. The new review
file is written only after all prompts complete, so an interrupted or invalid
session must be restarted. A packet is not itself a review record.

For a correction, use `correct_draft` above, audit the complete new dataset,
export the changed example again, and record a fresh decision against its new
hash. A correction itself is not an acceptance. The same command supports
`--split test` for actual held-out labels; it does not generate labels or reviews.
