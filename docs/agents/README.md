# T06 Agent Contracts

T06 provides deterministic, dependency-injected building blocks under
`services/agentic/`:

- `orchestrator.py`: bounded retries, timeout failures, budget pause/approval,
  trace events, and selective rerun tracking.
- `debate.py`: lexical gap and skeptic leads with an M8 exact-match filtering helper.
  The legacy Boolean callback helper is not used by Discover and does not
  establish that an objection is evidence-backed.
- `scorers.py`: four concurrent M9 lanes mapped exactly once to six dimensions;
  missing evidence produces abstention instead of a guessed score.
- `guardrails.py`: input length rails, prompt-injection detection, fail-closed
  evidence verification, and budget approval checks.
- `model_fallback.py`: local provider first, bounded retry, then injectable
  hosted fallback with `fallback_used` telemetry.

These modules use injected providers because T07 retrieval and the real M10
model are not yet available. They do not claim successful retrieval, model
training, or verdict completion. M11 remains the deterministic verdict
authority.

## Fine-tuning preparation

```bash
python fine_tuning/prepare_dataset.py --output fine_tuning/data/train.jsonl
python fine_tuning/compare.py --base 0.0 --finetuned 0.0 --hosted 0.0
```

The comparison command records externally measured values only; replace the
example values with observed evaluation results. Model weights and secrets are
never committed.
