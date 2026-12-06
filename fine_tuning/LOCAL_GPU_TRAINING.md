# Local GPU training notes

These are preparation notes, not a training result. No model was downloaded or
trained for this document. The current data and review gates are described in
[README.md](README.md) and [T06_COMPLIANCE.md](T06_COMPLIANCE.md); they are not
yet satisfied. Existing pilot responses are drafts, not human dataset reviews.

The trainer uses LoRA (not quantized QLoRA): rank 16, alpha 32, dropout 0.05,
all linear modules. Its defaults are three epochs, learning rate 2e-4, batch
size 1 and seed 42. It does not expose a quantization, mixed precision, gradient
accumulation, or adapter-merge option. GPU memory use depends on the model,
sequence lengths, precision and library versions; no capacity is guaranteed.

Before a future run, use a compatible local Python environment with PyTorch,
transformers, datasets, peft, accelerate and trl. Verify the installed PyTorch
sees the intended GPU with `python -c "import torch; print(torch.__version__, torch.cuda.is_available(), torch.cuda.device_count())"`.
Record the GPU, driver, package versions and available memory. This CUDA check
does not establish that training will fit or that the dependencies are compatible.

Prepare a locally available 1B–3B chat model and tokenizer with an immutable
revision, a new empty adapter output directory, valid reviewed data and the
real, separately recorded approval for the exact combined policy bytes. The
trainer checks the rubric hash, hosted provenance, split integrity, at least
300 hosted scorer drafts with 60 accepted human reviews, and evidence-backed
coverage of six dimensions and all score levels. A fully human-checked held-out
test set and a separate verdict tuning set are needed for official evaluation;
do not train or tune on them. The dimension extracts do not replace the
hash-bound combined policy in `--rubric`.

Once those prerequisites are actually met, from the repository root, use the
existing invocation in [README.md](README.md#future-training-prediction-and-evaluation)
with local model and output paths and a genuine approval record. Set
`HF_HUB_OFFLINE=1` and `TRANSFORMERS_OFFLINE=1` in the training environment to
avoid downloads; missing local artifacts then cause failure. Confirm the model
and tokenizer load locally before allocating a training run. Do not bypass the
review gates or create placeholder approvals. The trainer writes adapter files,
tokenizer files and `run.json`, including split hashes and settings; preserve
these with actual hardware and environment details. Adapter merging and serving
are separate, currently unverified steps. Evaluate base, tuned and hosted
outputs on the same independently checked held-out examples using the commands in
the README, recording actual measured results and limitations.
