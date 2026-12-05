# T07 Knowledge Base and Ingestion

The T07 primitives are under `services/knowledge/`:

- `tool_layer.py` is the M5 policy boundary. It validates HTTP(S) URLs,
  rejects local/private hosts, enforces an allow-list, applies injected
  `robots.txt` decisions and per-domain limits, caches responses, and removes
  model-directed instruction patterns.
- `scouts.py` contains Hacker News, GitHub, and YC adapters. They receive an
  M5 fetch function; they do not call the network directly and isolate source
  failures.
- `cards.py` provides stable source-based card IDs, deterministic chunks, and
  idempotent upserts.
- `retrieval.py` provides deterministic lexical/vector-like score fusion,
  source/date/niche filters, stable ordering, and source-linked citations.
- `analyst.py` computes named niches, monthly counts, trend labels, and a
  numeric gap feature.

## Retrieval gate

`eval/retrieval_cases.jsonl` contains 20 hand-written cases. Run:

```bash
python eval/retrieval_gate.py \
  --cases eval/retrieval_cases.jsonl \
  --min-recall-at-k 0.80 \
  --min-citation-rate 0.95
```

The committed fixture is explicitly synthetic and exists to validate the
pipeline contract. It must not be reported as live public-source evidence.
The public metadata snapshot and reproducible card conversion are described in
`data/kb/README.md`. The original response bodies were not retained; the
manifest therefore cannot independently establish historical source contents.
