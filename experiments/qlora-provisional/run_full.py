"""Run a provisional local QLoRA job on non-test draft data.

This is intentionally separate from fine_tuning.train: official training remains
gated on hosted provenance and genuine human reviews. The output is provisional
and must not be presented as official assignment evidence.
"""
from __future__ import annotations

import json
import os
import random
import time
from pathlib import Path

os.environ.setdefault("HF_HUB_OFFLINE", "1")
os.environ.setdefault("TRANSFORMERS_OFFLINE", "1")
os.environ.setdefault("WANDB_DISABLED", "true")

import torch
from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig


ROOT = Path(__file__).resolve().parents[2]
MODEL_DIR = ROOT / "models" / "Qwen2.5-1.5B-Instruct"
DATA = ROOT / ".tmp-t06-draft" / "train.jsonl"
OUT = ROOT / ".tmp-t06-provisional-qlora-v2"
LOG = OUT / "metrics.jsonl"
SEED = 42
EPOCHS = 3
GRADIENT_ACCUMULATION = 8
LR = 2e-4
MAX_LENGTH = 1024


def write(log, payload: dict) -> None:
    payload["timestamp"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
    line = json.dumps(payload, ensure_ascii=False)
    print(line, flush=True)
    log.write(line + "\n")
    log.flush()


def main() -> None:
    if OUT.exists() and any(OUT.iterdir()):
        raise RuntimeError(f"output directory must be empty: {OUT}")
    OUT.mkdir(parents=True, exist_ok=True)
    random.seed(SEED)
    torch.manual_seed(SEED)
    torch.cuda.manual_seed_all(SEED)
    started = time.perf_counter()
    with LOG.open("w", encoding="utf-8", buffering=1) as log:
        tokenizer = AutoTokenizer.from_pretrained(str(MODEL_DIR), local_files_only=True)
        if tokenizer.pad_token is None:
            tokenizer.pad_token = tokenizer.eos_token
        rows = [json.loads(line) for line in DATA.read_text(encoding="utf-8").splitlines() if line.strip()]
        examples = []
        origins: dict[str, int] = {}
        for row in rows:
            origins[row.get("origin", "unknown")] = origins.get(row.get("origin", "unknown"), 0) + 1
            messages = row["messages"]
            prompt = tokenizer.apply_chat_template(messages[:-1], tokenize=True, add_generation_prompt=True,
                                                   return_dict=False)
            full = tokenizer.apply_chat_template(messages, tokenize=True, add_generation_prompt=False,
                                                 return_dict=False)
            if len(full) <= MAX_LENGTH and len(prompt) < len(full):
                examples.append((row["id"], full, len(prompt)))
        if not examples:
            raise RuntimeError("no eligible training examples")
        dtype = torch.bfloat16 if torch.cuda.is_bf16_supported() else torch.float16
        write(log, {"event": "start", "provisional": True, "gpu": torch.cuda.get_device_name(0),
                    "model": str(MODEL_DIR), "data": str(DATA), "rows": len(rows),
                    "eligible_examples": len(examples), "origins": origins, "epochs": EPOCHS,
                    "gradient_accumulation": GRADIENT_ACCUMULATION, "learning_rate": LR,
                    "max_length": MAX_LENGTH, "dtype": str(dtype), "torch": torch.__version__})
        quant = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4",
                                   bnb_4bit_use_double_quant=True, bnb_4bit_compute_dtype=dtype)
        model = AutoModelForCausalLM.from_pretrained(str(MODEL_DIR), local_files_only=True,
                                                     quantization_config=quant, device_map={"": 0},
                                                     dtype=dtype, use_kernels=False)
        model.config.use_cache = False
        model = prepare_model_for_kbit_training(model, use_gradient_checkpointing=True,
                                                gradient_checkpointing_kwargs={"use_reentrant": False})
        model = get_peft_model(model, LoraConfig(r=16, lora_alpha=32, lora_dropout=0.05,
                                                 target_modules="all-linear", task_type="CAUSAL_LM"))
        model.train()
        optimizer = torch.optim.AdamW((p for p in model.parameters() if p.requires_grad), lr=LR)
        trainable, total = model.get_nb_trainable_parameters()
        write(log, {"event": "model_ready", "trainable": trainable, "total": total,
                    "gradient_checkpointing": model.is_gradient_checkpointing,
                    "allocated_mib": round(torch.cuda.memory_allocated() / 2**20, 2)})
        step = 0
        optimizer_steps = 0
        for epoch in range(1, EPOCHS + 1):
            order = list(range(len(examples)))
            random.Random(SEED + epoch).shuffle(order)
            optimizer.zero_grad(set_to_none=True)
            for position, index in enumerate(order, 1):
                example_id, tokens, prompt_length = examples[index]
                ids = torch.tensor([tokens], device="cuda")
                labels = ids.clone()
                labels[:, :prompt_length] = -100
                loss = model(input_ids=ids, attention_mask=torch.ones_like(ids), labels=labels).loss
                if not torch.isfinite(loss):
                    raise RuntimeError(f"non-finite loss at epoch {epoch}, example {example_id}")
                (loss / GRADIENT_ACCUMULATION).backward()
                step += 1
                if position % GRADIENT_ACCUMULATION == 0 or position == len(order):
                    grad_norm = torch.nn.utils.clip_grad_norm_((p for p in model.parameters() if p.requires_grad), 1.0)
                    optimizer.step()
                    optimizer.zero_grad(set_to_none=True)
                    optimizer_steps += 1
                    if optimizer_steps % 10 == 0 or position == len(order):
                        torch.cuda.synchronize()
                        write(log, {"event": "step", "epoch": epoch, "step": optimizer_steps,
                                    "examples_seen": step, "loss": float(loss.detach()),
                                    "gradient_norm": float(grad_norm),
                                    "peak_allocated_mib": round(torch.cuda.max_memory_allocated() / 2**20, 2),
                                    "peak_reserved_mib": round(torch.cuda.max_memory_reserved() / 2**20, 2)})
            checkpoint = OUT / f"checkpoint-epoch-{epoch}"
            model.save_pretrained(checkpoint, safe_serialization=True)
            tokenizer.save_pretrained(checkpoint)
            write(log, {"event": "checkpoint", "epoch": epoch, "path": str(checkpoint)})
        model.save_pretrained(OUT / "adapter", safe_serialization=True)
        tokenizer.save_pretrained(OUT / "adapter")
        (OUT / "run.json").write_text(json.dumps({
            "provisional": True, "base_model": str(MODEL_DIR), "data": str(DATA),
            "epochs": EPOCHS, "gradient_accumulation": GRADIENT_ACCUMULATION,
            "learning_rate": LR, "max_length": MAX_LENGTH, "optimizer_steps": optimizer_steps,
            "peak_allocated_mib": round(torch.cuda.max_memory_allocated() / 2**20, 2),
            "peak_reserved_mib": round(torch.cuda.max_memory_reserved() / 2**20, 2),
            "elapsed_seconds": round(time.perf_counter() - started, 2),
        }, indent=2) + "\n", encoding="utf-8")
        write(log, {"event": "complete", "provisional": True, "adapter": str(OUT / "adapter"),
                    "optimizer_steps": optimizer_steps,
                    "elapsed_seconds": round(time.perf_counter() - started, 2)})


if __name__ == "__main__":
    main()
