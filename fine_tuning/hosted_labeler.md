# Hosted draft labeler

`python -m fine_tuning.hosted_labeler --help` lists all options. The default is an
estimate only; it does not create directories, require credentials, or contact a
provider. Add `--live` and `--rubric-approval PATH` only after a human has
approved the exact rubric bytes and explicitly authorized paid calls. See
`PILOT_RUN.md` for the Together AI pilot. Together uses `TOGETHER_API_KEY`;
OpenAI uses `OPENAI_API_KEY`. The selected Together model is an alias, not an
independently verified immutable version. The raw response records the provider's
returned model identifier.

Example dry run, from the repository root (replace the model placeholders):

```powershell
python -m fine_tuning.hosted_labeler --provider openai --data-dir fine_tuning/data/t06-scorer-300-evidence --output-dir fine_tuning/hosted-train-draft --run-dir fine_tuning/hosted-train-journal --rubric rubrics/rubric-v1-proposed.md --model MODEL_ID --model-version IMMUTABLE_MODEL_VERSION --split train --batch-size 20 --token-budget 5000000 --max-output-tokens 2048
```

After the rubric is genuinely approved and paid calls explicitly authorized,
set `OPENAI_API_KEY` securely in the environment and append `--rubric-approval
PATH_TO_REAL_APPROVAL.json --live` to the command. Repeat the identical command
to resume a batch until complete. To produce held-out draft labels, use the
completed training output as `--data-dir`, a new `--output-dir` and `--run-dir`,
and `--split test`; keep the test examples separate from training. Review the
two sets with `fine_tuning/HUMAN_REVIEW.md`.

`--split train`, `--split validation`, and `--split test` start separate runs and output directories.
Only rule-teacher scorer targets in the selected split are replaced; other rows
and split membership are preserved, and the other two split files are copied
byte for byte. Test drafts remain held-out review data, never training data.
All hosted rows are unreviewed and need new content-bound human reviews.

A live invocation reserves at most `--batch-size` requests; rerun the same
command to resume. `--token-budget` limits the sum of reservations across the
whole run, including uncertain requests. Each reservation is UTF-8 payload bytes
plus `--max-output-tokens`. This is a planning proxy, not a tokenizer or a hard
provider-side token or cost guarantee. The provider enforces the requested
maximum output tokens; use provider billing controls for an actual spending cap.
One process at a time may use a journal. A leftover `.labeling.lock` indicates
an interrupted run and must be investigated before a person removes it. The
deduplication guarantee is per journal: creating a new journal for the same
dataset can repeat billable requests, so reconcile existing runs first.

Use separate, new source, output and journal directories. Materialization occurs
only after all responses validate, with exclusive creation and no overwrite.
Keep the journal: `.request.json` is written before a request and `.response.json`
contains the exact response bytes and is hashed in the output row. If a request
has no response file, its outcome is uncertain. There are no automatic retries;
reconcile it with the provider and, only if the exact original response can be
recovered, place those exact bytes at the corresponding response filename before
resuming. Do not delete a reservation and retry an uncertain request. An invalid
response also stops the run and remains preserved for investigation. Output
creation interrupted partway leaves a partial directory that is never overwritten;
choose another output directory and resume using the same journal.

For offline partial recovery, use the original run arguments and approval with
`--recover-partial` in place of `--live`, and choose a new output directory. The
command checks the journal binding and saved requests, exports valid responses,
and leaves invalid, uncertain, and unattempted rows unchanged. The manifest and
command output list those IDs; the raw journal is preserved. This creates a
snapshot for review, not a replacement journal: continue any authorized live
run against the original source and journal, with a different output directory.
An invalid or uncertain request still blocks ordinary resume and is never
automatically retried. Recovery makes no provider requests.

`source_dataset_sha256` hashes canonical JSON mapping the three split names to
SHA-256 hashes of the original split bytes. Each hosted row records that mapping,
the original row's `source_content_sha256`, raw response hash and filename,
model and version, selected split, endpoint, output limit, rubric hash, and the
rubric approval binding. Each row records the absolute raw-response directory
and filename, so chained split-labeling outputs retain their original links.
Keep or relocate the journals with care: absolute paths are machine-specific.
`content_sha256` binds the final three messages.
Training reconstructs its system prompt from the same approved rubric bytes
used for labeling. Hashes and journal records do not prove provider identity,
semantic support, or that a reviewer performed a review.
