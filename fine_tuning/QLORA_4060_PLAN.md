# Local QLoRA plan (2026-12-05)

Recommend Qwen2.5-1.5B-Instruct for the first experiment: its [official card](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct) reports 1.54B parameters and Apache-2.0. The [3B card](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct) reports 3.09B, and its [Qwen Research license](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE) limits use to research/evaluation absent a commercial license. Both are causal decoder transformers with RoPE, SwiGLU, RMSNorm, grouped query attention and tied embeddings; 1.5B has 28 layers and 3B has 36. Each card claims improved JSON output, not guaranteed schema or factual correctness. Test valid JSON, schema, six dimensions, citation membership, abstention and scoring quality on independently reviewed held-out data.

The official file listings report [3.09 GB weights](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/tree/main) for 1.5B and [3.97 + 2.2 GB weights](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/tree/main) for 3B; GB here is the listing's decimal unit. At a hypothetical four bits for every parameter, parameter storage alone is 0.72 GiB and 1.44 GiB respectively (parameters times 0.5 bytes / 2^30). This is a lower bound, not measured VRAM: embeddings and other modules may remain higher precision, and quantization metadata, adapters, gradients, optimizer, activations, logits and CUDA allocations add memory. Plausible initial planning ranges are 3–6 GiB for 1.5B and 5–8+ GiB for 3B at batch 1 and 2048 tokens, highly dependent on implementation and length. Neither fit is established; especially 3B can OOM. Measure actual peak allocated/reserved memory in a future authorized smoke run.

The public Hugging Face model metadata returned immutable revision
`989aa7980e4cf806f80c7fef2b1adb7bc71aa306` for the 1.5B candidate on
2026-12-05. Record this revision when separately authorized to obtain the
weights. Metadata inspection did not download model weights.

Observed Windows WDDM RTX 4060 Laptop GPU: 8188 MiB total, 947 MiB occupied at inspection, variable desktop use. `.venv-t06-gpu` has torch 2.11.0+cu128, CUDA runtime 12.8, transformers 5.26.0, peft 0.22.0, bitsandbytes 0.50.2, accelerate 1.16.0, trl 1.19.0, datasets 5.2.0; CUDA and bitsandbytes import succeeded. The driver reports CUDA 13.4 capability, which is not the PyTorch runtime version. [Hugging Face documentation](https://huggingface.co/docs/transformers/quantization/bitsandbytes) lists Windows NVIDIA and NF4 support; importing does not prove training kernels work.

`train.py --qlora` opts into local-only model/tokenizer loading, NF4 double quantization, FP16 compute, batch 1 by default, gradient accumulation 4, gradient checkpointing, and existing all-linear LoRA rank 16/alpha 32. It refuses examples longer than 2048 tokens by default before loading model weights; raise the limit only after measuring memory and ensuring full examples fit. Existing rubric approval, human review, provenance, split and output gates still apply. Training renders the exact content-hashed messages rather than silently inserting a different rubric instruction. The rubric approval is checked separately; fuller instructions must be included in the messages and covered by the applicable reviews. The trainer uses full sequence loss, not assistant-only loss. Quantized trainer integration, stability and memory remain untested; FP16 can overflow. Record immutable artifact revision and dependency versions; local artifact version is a user-provided label, not a verified content hash.

Future work after satisfying gates and separately arranging an authorized local model: baseline on reviewed validation data, run a short smoke test and inspect GPU peak and loss, then train and compare to baseline. Keep test data held out until final evaluation. Validate JSON and semantic evidence support; retry or abstain on invalid output. Existing draft data may not satisfy the gates. No model download or training was performed for this plan.

Training now renders the exact content-hashed row messages, including their original system instruction; no hosted labeling prompt is substituted. The existing 60 accepted human reviews bind those rows, while remaining eligible drafts retain their provenance checks. The approved rubric is validated separately and is not automatically inserted into the training prompt. If fuller rubric instructions are desired, prepare revised rows and obtain new content-bound reviews rather than silently changing reviewed content. Existing reviews cannot establish that a newly inserted prompt was reviewed.

To prepare a separate rule-teacher source before labeling, use `python -m fine_tuning.prepare_rubric_source --source-dir SOURCE --output-dir NEW_DIRECTORY --rubric RUBRIC --approval APPROVAL`. This validates the actual human approval and embeds the scoring-compatible rubric in each training scorer message before recalculating its hash. It does not label, review, or train anything; existing reviews of altered messages are invalid. Validation and test files are copied byte for byte. The long rubric plus request and answer may exceed the default 2048-token gate. Measure exact rendered lengths using the intended tokenizer when the model is separately authorized; raising the limit increases possible VRAM use. Do not truncate examples or assume this dataset is training-ready.

The final prepared source is `data/t06-public-hn-replacement-v7-rubric-source`, derived from `data/t06-public-hn-replacement-v7`. It preserves the v7 training requests and answers, including its replacement and evidence changes; its manifest records the source split hashes. The earlier YC v4 rubric source is a separate intermediate dataset.

Its rule-teacher answers are placeholders from the prior scorer and do not
necessarily contain the five check states required by the embedded rubric.
They are not suitable training labels: obtain validated hosted drafts and
genuine reviews before training. Validation and test retain their prior
prompts and answers and still require independent human-checked evaluation
preparation. The recorded rubric approval should also be checked for its
intended scope before any later training use.

Example shape only (replace placeholders with actual reviewed files and a locally available model):

```powershell
.\.venv-t06-gpu\Scripts\python.exe -m fine_tuning.train --qlora --model LOCAL_MODEL_PATH --model-revision LOCAL_ARTIFACT_VERSION --output EMPTY_OUTPUT_DIR --data-dir REVIEWED_DATA_DIR --reviews REVIEWS_JSONL --rubric APPROVED_RUBRIC --rubric-approval APPROVAL_JSON --batch-size 1 --gradient-accumulation 4 --max-length 2048
```
