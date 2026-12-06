# M10 evidence enrichment (pilot)

Status: **PILOT, UNLABELLED** (2026-12-06). No model, labelling API or human
review was used. Nothing here is a training label.

## Why

Every scorer example in `fine_tuning/data/t06-scorer-300-evidence` carries one
listing of under 200 characters, such as a one-line GitHub description. The
rubric's checks need things like "at least two target users report the
problem" or "at least two alternatives assessed", which one line cannot show.
The rule teacher and the earlier hosted runs abstained on every dimension.

## What the pilot adds

`build_packs.py` adds public evidence for each idea, through the M5
`ToolLayer` (host allow-list, robots.txt, rate limit, instruction sanitising),
paced per host, with a receipt for every request:

| Idea type | Added evidence | Rubric checks it can inform |
|---|---|---|
| GitHub repository | README excerpt, licence/language metadata, 3 most-discussed issues, HN comments naming the repo | demand, feasibility, risk |
| Show HN post | the post text and up to 5 longest top-level comments | demand, competition, differentiation |
| YC company | HN comments naming the company (whole-word, case-sensitive; job posts skipped) | demand, competition |
| All | up to 3 knowledge-base cards sharing two or more uncommon terms or tags | competition |

GitHub is used unauthenticated (60 requests an hour): committed scripts must
not read tokens.

Pilot, 4 ideas per type: evidence items per idea went from **1** to between
2 and 12 (`pilot/summary.json`). Every item was read by hand for relevance.
GitHub and Show HN packs were mostly on topic. YC packs are weaker: one
company had only one alternative left after job posts were removed, and one
untypical job post still got through. All text is untrusted and unverified.

`make_dataset.py` writes a new dataset copy with the enriched inputs. It drops
any added item that shares a card or URL with validation or test, then runs the
repository's `validate_splits`. `fine_tuning/data/m10-enriched-pilot` (12
enriched rows plus the 60 curated rows; validation and test byte-identical)
passes `validate_splits` and `audit_dataset`.

## Next step: a 10-example labelling pilot (needs a person)

This sends 10 requests to Groq, one per run. Run it only with a free-tier key
you created, set in your own shell, never written to a file.

The Groq free tier for `qwen/qwen3.8-27b` allows 8,000 tokens per minute and
200,000 per day (checked 2026-12-06). One request is about 2,700-4,400 input
tokens plus up to 800 output tokens (the labeler's own cap), so send **one request per run and wait
70 seconds**. A 429 response is recorded as an *uncertain* request and the
labeler refuses to continue until a person reconciles the journal; it never
resends. Keep every argument identical on every run: the journal is bound to it.

Dry run first (sends nothing, needs no key):

```powershell
python -m fine_tuning.hosted_labeler --provider groq --data-dir fine_tuning/data/m10-enriched-pilot --output-dir fine_tuning/m10-enriched-pilot-labeled --run-dir fine_tuning/m10-enriched-pilot-journal --rubric rubrics/rubric-v1-proposed.md --model qwen/qwen3.8-27b --model-version qwen/qwen3.8-27b --split train --pilot --pilot-size 10 --batch-size 1 --token-budget 1000000 --max-output-tokens 800
```

Live, 10 runs of one request each, stopping at the first error:

```powershell
$k = Read-Host 'Groq API key' -AsSecureString
$env:GROQ_API_KEY = [Runtime.InteropServices.Marshal]::PtrToStringAuto([Runtime.InteropServices.Marshal]::SecureStringToBSTR($k))
for ($i = 1; $i -le 10; $i++) {
  Write-Host "request $i of 10"
  python -m fine_tuning.hosted_labeler --provider groq --data-dir fine_tuning/data/m10-enriched-pilot --output-dir fine_tuning/m10-enriched-pilot-labeled --run-dir fine_tuning/m10-enriched-pilot-journal --rubric rubrics/rubric-v1-proposed.md --model qwen/qwen3.8-27b --model-version qwen/qwen3.8-27b --split train --pilot --pilot-size 10 --batch-size 1 --token-budget 1000000 --max-output-tokens 800 --rubric-approval fine_tuning/rubric-approval.json --confirm-free-tier --live --continue-after-invalid
  if ($LASTEXITCODE -ne 0) { Write-Host "stopped: exit code $LASTEXITCODE"; break }
  if ($i -lt 10) { Start-Sleep -Seconds 70 }
}
Remove-Item Env:GROQ_API_KEY; Remove-Variable k
```

If it stops with an error, do not run it again and do not delete anything in
the journal folder; the error is saved under `errors/` in the journal.

Success means most of the 10 answers score some dimensions with cited
evidence instead of abstaining. If they still abstain, the evidence is not
enough and the full run should not go ahead.

## Screenshots

Captured by the student from their own PowerShell window on 2026-12-06. The
key appears only as asterisks.

- `docs/reports/evidence/S05-groq-pilot-dry-run.png`: the dry run prints an
  estimate for 10 requests (117,335 reserved tokens by the byte-count proxy, not
  provider billing) and the 10 selected example IDs; nothing was sent.
- `docs/reports/evidence/S06-groq-pilot-live-start.png`: the key is entered
  hidden and the paced live loop starts at "request 1 of 10". It shows the
  start only, not the outcome.

## Full run (only after a good pilot)

```bash
python -m fine_tuning.evidence_v2.build_packs --per-source 100 --output-dir fine_tuning/evidence_v2/full
python -m fine_tuning.evidence_v2.make_dataset --packs fine_tuning/evidence_v2/full/packs.jsonl --output-dir fine_tuning/data/m10-enriched-300
```

About 200 GitHub API requests at 60 an hour: roughly 3.5 hours. Then label
all 300 with the command above (without `--pilot`), review 60 with
`fine_tuning/HUMAN_REVIEW.md`, and train.

At about 5,000 tokens per request, the free tier's 200,000 tokens per day
allow roughly 40 requests a day, so labelling 300 takes about 8 days unless
the prompt is shortened. Decide this after the pilot.
