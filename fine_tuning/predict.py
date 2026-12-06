"""Record responses from a local chat model, optionally with a LoRA adapter."""

from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

from fine_tuning.dataset import read_rows


def validate_examples(rows: list[dict]) -> None:
    ids = [row.get("id") for row in rows]
    if (
        not rows
        or any(not isinstance(key, str) or not key for key in ids)
        or len(set(ids)) != len(ids)
    ):
        raise ValueError("examples must have unique nonempty IDs")
    if any(
        not isinstance(row.get("messages"), list) or len(row["messages"]) < 2
        for row in rows
    ):
        raise ValueError("examples must contain prompt and answer messages")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", required=True)
    parser.add_argument(
        "--model-revision",
        required=True,
        help="immutable base model revision or local artifact version",
    )
    parser.add_argument("--adapter")
    parser.add_argument("--examples", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--max-new-tokens", type=int, default=1024)
    args = parser.parse_args()
    examples = read_rows(args.examples)
    validate_examples(examples)
    if args.output.exists():
        raise ValueError("prediction output already exists; choose a new path")
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer

    tokenizer = AutoTokenizer.from_pretrained(
        args.model, revision=args.model_revision, local_files_only=True
    )
    model = AutoModelForCausalLM.from_pretrained(
        args.model,
        revision=args.model_revision,
        device_map="auto",
        local_files_only=True,
        use_kernels=False,
    )
    if args.adapter:
        from peft import PeftModel

        model = PeftModel.from_pretrained(model, args.adapter)
    model.eval()
    predictions = []
    for row in examples:
        inputs = tokenizer.apply_chat_template(
            row["messages"][:-1],
            tokenize=True,
            add_generation_prompt=True,
            return_tensors="pt",
            return_dict=False,
        ).to(model.device)
        if torch.cuda.is_available():
            torch.cuda.synchronize()
        started = time.perf_counter()
        with torch.inference_mode():
            output = model.generate(
                inputs,
                max_new_tokens=args.max_new_tokens,
                do_sample=False,
                pad_token_id=tokenizer.eos_token_id,
            )
        if torch.cuda.is_available():
            torch.cuda.synchronize()
        latency_ms = (time.perf_counter() - started) * 1000
        predictions.append(
            {
                "id": row["id"],
                "response": tokenizer.decode(
                    output[0][inputs.shape[-1] :], skip_special_tokens=True
                ),
                "latency_ms": latency_ms,
            }
        )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in predictions),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
