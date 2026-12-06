# Provisional artifact manifest

Selected adapter and evaluation artifacts are stored durably under
`models/artifacts/provisional-qlora-20261205/`.

The adapter contains the LoRA configuration, weights, chat template and
tokenizer configuration. Epoch checkpoints, run metadata, logs, predictions,
evaluation JSON and the actual M10 endpoint response are in the same directory.
The base model is local-only and is not committed.

| Artifact | SHA-256 |
|---|---|
| `run.json` | `DA00D9D4223BDE5E2AA9C473F33F2C2346D35495887AD84E46E1569CEA8ECC0B` |
| `metrics.jsonl` | `85366FD36E02E07AE65D0B818B9ADD171F9754069CC76D9E9CD9FB6642005E29` |
| `base-1024-eval.json` | `31CF3F060C9BC42CA447DF094E34C22C805B21AB9AB08E7A856B13278572F4F5` |
| `tuned-1024-eval.json` | `7517416C5D174E2C5239C54323531D749468B2A680AC669FC4A8EC485B5DBD01` |
| `endpoint-response.json` | `B36681F4F0ADF6A69211BEE0325A0F1AAB1A6EBF693CD583A732C42FCFC7B93C` |
| `adapter/adapter_config.json` | `89BF125AE6EE0F8CAAAC82BEBDE7830CB37991B01AFA00F415A062637DA310A4` |
| `adapter/adapter_model.safetensors` | compute locally; not tracked or copied into package |

The copied package files are convenience snapshots. Recompute hashes against
the durable artifact directory before a release. Do not add `models/`, base
weights, virtual environments, temporary caches, API keys, or hosted journal
secrets to Git.
