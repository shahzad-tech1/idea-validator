#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
OUT_DIR="${ROOT_DIR}/eval/results/nightly"
mkdir -p "$OUT_DIR"
python "${ROOT_DIR}/eval/agenticops_eval.py" --cases "${ROOT_DIR}/tests/eval/replay_cases.json" --output "${OUT_DIR}/agenticops.json"
python "${ROOT_DIR}/eval/retrieval_gate.py" --cases "${ROOT_DIR}/eval/retrieval_cases.jsonl" --min-recall-at-k 0.80 --min-citation-rate 0.95 --output "${OUT_DIR}/retrieval.json"
python "${ROOT_DIR}/eval/verdict_tuning.py" --cases "${ROOT_DIR}/eval/verdict_cases.jsonl" --output "${OUT_DIR}/verdict.json"
for report in "${OUT_DIR}"/*.json; do
  test -s "$report"
  python -c 'import json, sys; json.load(open(sys.argv[1], encoding="utf-8"))' "$report"
done
printf '{"status":"passed","reports":3}\n' > "${OUT_DIR}/manifest.json"
