# Reproduction commands

Run from `D:\SCD_Project` in PowerShell. Do not commit model weights or secrets.

## Verify branch and package

```powershell
git switch feat/t06-reviewable-data
git status --short --branch
Get-ChildItem docs/submission/final
```

## Verify the recorded adapter and evaluations

```powershell
Get-ChildItem models/artifacts/provisional-qlora-20261205/adapter
Get-FileHash models/artifacts/provisional-qlora-20261205/adapter/adapter_model.safetensors -Algorithm SHA256
Get-Content models/artifacts/provisional-qlora-20261205/run.json
Get-Content models/artifacts/provisional-qlora-20261205/base-1024-eval.json
Get-Content models/artifacts/provisional-qlora-20261205/tuned-1024-eval.json
```

The base model is expected at `models/Qwen2.5-1.5B-Instruct` and is deliberately
not tracked. The preserved provisional adapter is
`models/artifacts/provisional-qlora-20261205/adapter`.

## Tests and lint

Run the complete suite once in the repository's documented environment:

```powershell
python -m pytest -q
ruff check .
```

If an optional dependency is unavailable, record the exact command and failure;
do not convert it into a pass.

## M10 evidence

The real in-process request is preserved in
`models/artifacts/provisional-qlora-20261205/endpoint-response.json` and copied
into this package as `endpoint-response.json`. It demonstrates HTTP 200 and a
valid six-dimension abstaining response. It does not demonstrate a supported
numeric score because no defensible numeric target was available.

## Retraining gate

Do not invoke `fine_tuning/train.py` unless at least 60 genuine human-checked
training rows with evidence-backed numeric targets have been recorded and
independently audited. Preserve the existing adapter if that gate is not met.
