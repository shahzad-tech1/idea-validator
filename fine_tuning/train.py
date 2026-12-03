"""Train a LoRA adapter from the reviewed dataset; model weights stay local."""

from __future__ import annotations

import argparse
import hashlib
import json
from importlib import metadata
from pathlib import Path

from fine_tuning.dataset import FT, canonical, load_reviewed_splits
from services.shared.schemas import DIMENSION_NAMES, ScoreRequest, ScoreResponse
from services.workflow_providers import public_url, safe_text, validate_evidence


def validate_rows(splits: dict[str, list[dict]]) -> None:
    """Validate dataset contracts and citation membership, not semantic support."""
    for split, rows in splits.items():
        if not rows:
            raise ValueError(f"{split} split must not be empty")
        for row in rows:
            if split == "train" and row.get("review_decision") == "rejected":
                raise ValueError("rejected examples must be corrected or removed before training")
            if row.get("rubric_version") != "rubric-v1":
                raise ValueError("unsupported rubric version")
            messages = row["messages"]
            if len(messages) != 3 or [m.get("role") for m in messages] != ["system", "user", "assistant"]:
                raise ValueError("expected system, user and assistant messages")
            payload = json.loads(messages[1]["content"])
            answer = json.loads(messages[2]["content"])
            if row.get("origin") == "m9_rule_teacher":
                request = ScoreRequest.model_validate(payload)
                validate_evidence(request.evidence)
                result = ScoreResponse.model_validate(answer)
                dimensions = [item.dimension for item in result.scores]
                if len(dimensions) != 6 or set(dimensions) != set(DIMENSION_NAMES):
                    raise ValueError("scorer must return exactly six dimensions")
                known = {item.evidence_id for item in request.evidence}
                for score in result.scores:
                    if score.rubric_version != row["rubric_version"] or not set(score.evidence_ids) <= known:
                        raise ValueError("invalid rubric or evidence citation")
                    if score.confidence > 0 and not score.evidence_ids:
                        raise ValueError("non-abstaining score has no evidence citation")
            elif row.get("origin") == "curated":
                for item in payload["listings"]:
                    public_url(item["url"])
                    safe_text(item["excerpt"])
                known = {item["id"] for item in payload["listings"]}
                if (payload.get("dimension") not in DIMENSION_NAMES or
                    answer.get("label") not in {"supported", "insufficient"} or
                    not isinstance(answer.get("evidence_ids"), list) or
                    not set(answer["evidence_ids"]) <= known or
                    not isinstance(answer.get("reason"), str) or not answer["reason"].strip() or
                    (answer["label"] == "supported") != bool(answer["evidence_ids"])):
                    raise ValueError("invalid curated claim or citation")
            else:
                raise ValueError("unknown example origin")


def validate_training_data(data_dir: Path, reviews: Path) -> list[dict]:
    """Validate all splits and recorded reviews before model libraries are loaded."""
    splits, _ = load_reviewed_splits(data_dir, reviews, min_train_scorer_reviews=60)
    validate_rows(splits)
    reviewed_dimensions: set[str] = set()
    score_levels: set[int] = set()
    for row in splits["train"]:
        if row.get("origin") != "m9_rule_teacher" or not row.get("hand_checked"):
            continue
        scores = ScoreResponse.model_validate_json(row["messages"][-1]["content"]).scores
        reviewed_dimensions.update(score.dimension for score in scores if score.confidence > 0 and score.evidence_ids)
        score_levels.update(int(score.score) for score in scores if score.confidence > 0 and score.evidence_ids)
    if reviewed_dimensions != set(DIMENSION_NAMES):
        raise ValueError("human-reviewed evidence-backed scores are required for all six dimensions")
    if score_levels != set(range(6)):
        raise ValueError("human-reviewed scores must cover all 0–5 score levels")
    # Only accepted examples are suitable as targets. Unreviewed drafts remain
    # available for review but must not drown out approved labels in training.
    return [row for row in splits["train"] if row.get("hand_checked")]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", required=True, help="1B–3B chat model identifier or local path")
    parser.add_argument("--model-revision", required=True, help="immutable model revision or local artifact version")
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--data-dir", type=Path, default=FT / "data")
    parser.add_argument("--reviews", type=Path, default=FT / "reviews/human.jsonl")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--epochs", type=int, default=3)
    parser.add_argument("--learning-rate", type=float, default=2e-4)
    parser.add_argument("--batch-size", type=int, default=1)
    args = parser.parse_args()
    rows = validate_training_data(args.data_dir, args.reviews)
    if args.epochs < 1 or args.batch_size < 1 or args.learning_rate <= 0:
        raise ValueError("epochs, batch size and learning rate must be positive")
    if args.output.exists() and any(args.output.iterdir()):
        raise ValueError("output directory must be empty")
    # Imports are deliberately deferred: preparing a draft needs no GPU packages.
    from datasets import Dataset
    from peft import LoraConfig
    from transformers import (
        AutoModelForCausalLM,
        AutoTokenizer,
        TrainingArguments,
        set_seed,
    )
    from trl import SFTTrainer

    set_seed(args.seed)
    tokenizer = AutoTokenizer.from_pretrained(args.model, revision=args.model_revision)
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token
    model = AutoModelForCausalLM.from_pretrained(args.model, revision=args.model_revision)
    dataset = Dataset.from_list([{"text": tokenizer.apply_chat_template(
        row["messages"], tokenize=False, add_generation_prompt=False)} for row in rows])
    config = LoraConfig(r=16, lora_alpha=32, lora_dropout=0.05,
                        target_modules="all-linear", task_type="CAUSAL_LM")
    training = TrainingArguments(output_dir=str(args.output), num_train_epochs=args.epochs,
                                 per_device_train_batch_size=args.batch_size, learning_rate=args.learning_rate, seed=args.seed,
                                 report_to="none", save_strategy="epoch")
    trainer = SFTTrainer(model=model, args=training, train_dataset=dataset,
                         peft_config=config, processing_class=tokenizer)
    trainer.train()
    trainer.save_model(str(args.output))
    tokenizer.save_pretrained(str(args.output))
    versions = {name: metadata.version(name) for name in ("torch", "transformers", "datasets", "peft", "accelerate", "trl")}
    hashes = {name: hashlib.sha256((args.data_dir / f"{name}.jsonl").read_bytes()).hexdigest()
              for name in ("train", "validation", "test")}
    (args.output / "run.json").write_text(canonical({
        "model": args.model, "model_revision": args.model_revision, "seed": args.seed,
        "epochs": args.epochs, "batch_size": args.batch_size, "learning_rate": args.learning_rate,
        "lora": {"r": 16, "alpha": 32, "dropout": 0.05, "target_modules": "all-linear"},
        "examples": len(rows), "split_sha256": hashes,
        "reviews_sha256": hashlib.sha256(args.reviews.read_bytes()).hexdigest(),
        "dependency_versions": versions,
    }) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
