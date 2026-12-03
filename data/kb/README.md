# Local knowledge base

`snapshot.jsonl` contains 1,500 normalized public metadata records: 500 each
from YC, Hacker News and GitHub. `sources.json` records request URLs, retrieval
times, response hashes and the snapshot hash. The snapshot hash is verifiable;
the original response bodies were not retained, so their hashes and individual
records cannot be independently verified against those historical responses.
The records are descriptions, not proof of demand or other business claims.

Run `python -m scripts.docs.build_kb_cards` from the repository root to validate
the snapshot and generate `cards.jsonl`. The converter checks the checksum,
source and URL hosts, duplicate IDs and URLs, text safety, schema and counts.
It leaves unsupported problem and customer fields empty. Compose mounts this
directory read-only and configures M6 to read the resulting cards. Do not put
private source content here. See `docs/api/WORKFLOW_EXECUTION.md`.
