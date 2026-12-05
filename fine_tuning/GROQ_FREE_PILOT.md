# Free hosted-labeling pilot with Groq

Groq documents a free tier and Qwen 3.8 27B structured JSON output. Model
availability and limits depend on the account; verify the account is actually
on the free tier and that this model is available before making any request.
The `--confirm-free-tier` option records your confirmation; the script cannot
inspect billing or prevent charges if the account is on a paid plan.

1. Review `rubrics/rubric-v1-proposed.md`. Only after a real human approves it,
   record the approval as described in `fine_tuning/HUMAN_REVIEW.md`.
2. Create a Groq account and API key, and verify the free tier in its console.
   Do not paste the key into a project file or a chat. In PowerShell:

   ```powershell
   $t06Key = Read-Host 'Groq API key' -AsSecureString
   $env:GROQ_API_KEY = [System.Net.NetworkCredential]::new('', $t06Key).Password
   Remove-Variable t06Key
   ```

3. The following is a dry run: it makes no requests and needs no key or approval.

   ```powershell
   python -m fine_tuning.hosted_labeler --provider groq --data-dir fine_tuning/data/t06-scorer-300-evidence --output-dir fine_tuning/groq-pilot-labeled --run-dir fine_tuning/groq-pilot-journal --rubric rubrics/rubric-v1-proposed.md --model qwen/qwen3.8-27b --model-version qwen/qwen3.8-27b --split train --pilot --batch-size 1 --token-budget 1000000 --max-output-tokens 2048
   ```

4. Only after rubric approval and confirming the free plan, append
   `--rubric-approval fine_tuning/rubric-approval.json --confirm-free-tier --live`
   to the dry-run command. Each invocation sends at most one request; repeat the
   same command to resume. Observe your account's rate limits and wait between
   invocations. The labeler never retries an uncertain request automatically: if
   a request receives a rate-limit error or has an uncertain outcome, stop and
   reconcile the journal before resuming as explained in `hosted_labeler.md`.
   Do not create a new journal to bypass rate limits or repeat uncertain requests.
5. Once complete, inspect it and export the separate human review worksheet:

   ```powershell
   python -m fine_tuning.pilot_report --data-dir fine_tuning/data/t06-scorer-300-evidence --run-dir fine_tuning/groq-pilot-journal --output groq-pilot-report.json
   python -m fine_tuning.export_reviews --data-dir fine_tuning/groq-pilot-labeled --split train --hosted-only --format markdown --output groq-pilot-review.md
   ```

Stop after the pilot. Check source relevance and evidence for each check; ID
membership alone is not proof. Only scale after a human reviews the pilot and
authorizes the next stage. No reviews, rubric approvals or responses are supplied.

Sources: https://console.groq.com/docs/billing-faqs,
https://console.groq.com/docs/structured-outputs, and
https://console.groq.com/docs/rate-limits.
