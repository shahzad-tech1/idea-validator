# Live retrieval implementation and verification

## Verified on 6 December 2026 (Asia/Karachi)

PR #32 is merged into dev. Dynamic collection work is separate.
M6 now requests collection through M6i when fewer than three qualifying records
exist. M6i queries the public HN search API through M5, preserving original text
and HN source URLs. SQLite primary keys deduplicate ingestion across retries.
M5 enforces its domain allow-list, GET-only HTTPS, public DNS addresses, bounded
responses, robots policy, request limits, response cache and sanitization.

M6 can use real 384-dimensional MiniLM embeddings through ONNX Runtime. It
compares the query with exact source passages, caches vectors in SQLite using
the model hash and passage text, and combines semantic admission with a lexical
topic check for marginal matches. The existing conservative lexical behavior
remains available when no embedding path is configured. Identical accepted
passages are deduplicated in semantic mode. Similarity is not a demand score.

## Model provisioning and local reproduction

The pre-existing `scd-local-demo-m6-knowledge-base:latest` runtime is required
by the local Dockerfile. Build it with the original M6 Dockerfile if absent.
Model artifacts are external and are not committed. Provision these exact files
from `sentence-transformers/all-MiniLM-L6-v2`, revision
`1110a243fdf4706b3f48f1d95db1a4f5529b4d41`:

| Remote file | Local file under `RETRIEVAL_MODEL_PATH` | SHA256 |
| --- | --- | --- |
| onnx/model_quint8_avx2.onnx | model.onnx | b941bf19f1f1283680f449fa6a7336bb5600bdcd5f84d10ddc5cd72218a0fd21 |
| tokenizer.json | tokenizer.json | be50c3628f2bf5bb5e3a7f17b1f74611b2561a3a27eeab05e5aa30f411572037 |

The downloaded model is 23,046,789 bytes. The tokenizer is 466,247 bytes.
The runtime used ONNX Runtime 1.32.0 and tokenizers 0.23.3.

```powershell
$env:RETRIEVAL_MODEL_PATH='D:/SCD_Retrieval_Model'
docker build -f docker/retrieval-local.Dockerfile -t idea-validator-retrieval:local .
docker compose -p scd-local-demo -f docker-compose.yml -f D:/SCD_Project/docker-compose.local-demo.yml -f docker-compose.retrieval.yml up -d --no-build --no-deps m5-tool-layer m6i-ingestion m6-knowledge-base
```

Only the three retrieval services were recreated. Existing application database
and Redis volumes were retained. `dynamic-evidence` persists collected records
and vectors. The running M6 service no longer relies on a source-code bind mount.

## Actual browser result

The original Discover question completed through the website at localhost:3001.
Run `e90d4c30-5173-4cc9-9963-7a3523441fd0` also completed through the gateway API,
with cache_hit=false and two returned sources:

- https://news.ycombinator.com/item?id=6299255 — discussion titled
  “School & university students working together on projects - the way forward?”
- https://news.ycombinator.com/item?id=3692453 — an entrepreneurship-course
  discussion whose source text describes team formation and project groups.

These are topically relevant discussion/context records, not independently
verified demand evidence. The unchanged scoring path still abstains.
`discover-live.png` is a real Playwright/Chrome capture of the completed page,
including the actual evidence links.

## Evaluation and limitations

`six-idea-results.json` records original snapshot, conservative snapshot and live
retrieval results, returned passages, semantic scores and measured latency for
six domains. The benchmark was run before the identical-passage deduplication
change, so its medical results include two HN discussions of the same headline.

| Case | Original results | Conservative results | Live results | Seconds |
| --- | ---: | ---: | ---: | ---: |
| Student project teammates | 10 | 0 | 2 | 0.93 |
| Team password management | 10 | 0 | 2 | 5.79 |
| Rooftop solar fault detection | 8 | 0 | 0 | 10.31 |
| Remote diabetes monitoring | 10 | 0 | 9 | 5.09 |
| Bank credit-card fraud | 10 | 0 | 7 | 6.25 |
| Quantum whale translation for underwater lawyers | 1 | 0 | 0 | 10.49 |

These counts are not precision or recall. An AI inspection found broad medical
and payment-processing context in the latter results; the requested independently
labeled precision@5/10 and rejection measurements remain unfinished. No human
labels or quality improvement metrics are claimed. The cold initial embedding
pass took 23.18 seconds; the vector cache must be warmed before interactive use
to avoid the existing upstream 20-second request timeout. The live collector
currently supports HN only; source routing, additional providers, freshness,
passage relevance and direct-versus-context classification need further work.

Focused tests: 34 passed without model provisioning; the optional real-model
paraphrase-ranking test passed with the local model. These tests do not establish
relevance precision over the live corpus.
