"""Train a LoRA adapter from the reviewed dataset; model weights stay local."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from datetime import date
from importlib import metadata
from pathlib import Path

from fine_tuning.dataset import FT, SCORER_ORIGINS, canonical, load_reviewed_splits
from fine_tuning.score_policy import validate_proposed_score
from services.shared.schemas import DIMENSION_NAMES, ScoreRequest, ScoreResponse
from services.workflow_providers import public_url, safe_text, validate_evidence


def training_review_binding(train_rows: list[dict], review_data: bytes) -> dict:
    """Bind accepted row content and all training review records, excluding other splits."""
    by_id = {row["id"]: row for row in train_rows}
    if len(by_id) != len(train_rows):
        raise ValueError("duplicate training example ID")
    records = []
    seen = set()
    for line in review_data.decode("utf-8").splitlines():
        record = json.loads(line)
        key = record["example_id"]
        if key not in by_id:
            continue
        if key in seen:
            raise ValueError("duplicate training review")
        seen.add(key)
        row = by_id[key]
        digest = hashlib.sha256(canonical(row["messages"]).encode()).hexdigest()
        if row.get("content_sha256") != digest or record.get("content_sha256") != digest:
            raise ValueError("stale training review")
        if (record.get("reviewer_kind") != "human" or record.get("decision") not in {"accepted", "rejected"}
                or not all(isinstance(record.get(field), str) and record[field].strip()
                           for field in ("reviewer", "note", "attestation_ref"))):
            raise ValueError("incomplete training review")
        date.fromisoformat(record["reviewed_on"])
        records.append(record)
    records.sort(key=lambda record: record["example_id"])
    accepted = [{"id": record["example_id"], "content_sha256": record["content_sha256"]}
                for record in records if record["decision"] == "accepted"]
    return {"accepted_count": len(accepted),
            "accepted_rows_sha256": hashlib.sha256(canonical(accepted).encode()).hexdigest(),
            "training_reviews_sha256": hashlib.sha256(canonical(records).encode()).hexdigest()}


def validate_rubric_approval(rubric: Path, approval: Path) -> dict:
    """Require an explicit human attestation bound to the exact rubric bytes."""
    policy = rubric.read_bytes()
    digest = hashlib.sha256(policy).hexdigest()
    text = policy.decode("utf-8")
    versions = re.findall(r"(?m)^rubric_version:\s*(\S+)\s*$", text)
    sections = re.findall(r"(?m)^## (demand_pain|competition|differentiation|feasibility|risk|learning)\s*$", text)
    if versions != ["rubric-v1"] or len(sections) != len(DIMENSION_NAMES) or set(sections) != set(DIMENSION_NAMES):
        raise ValueError("rubric policy must declare rubric-v1 and all six dimension sections")
    for name in DIMENSION_NAMES:
        section = re.search(rf"(?ms)^## {re.escape(name)}\s*\n(.*?)(?=^## |\Z)", text)
        checks = re.findall(r"\b([1-5])\s+`([a-z][a-z0-9_]*)`\s*:\s*[^;|\n]+", section.group(1)) if section else []
        if [number for number, _ in checks] != list("12345") or len({key for _, key in checks}) != 5:
            raise ValueError(f"rubric policy requires five named scoring checks for {name}")
    record = json.loads(approval.read_text(encoding="utf-8"))
    if (record.get("rubric_sha256") != digest or record.get("rubric_version") != "rubric-v1"
            or record.get("reviewer_kind") != "human"
            or record.get("decision") != "approved"
            or not all(isinstance(record.get(field), str) and record[field].strip()
                       for field in ("reviewer", "attestation_ref"))):
        raise ValueError("rubric requires a content-bound human approval")
    date.fromisoformat(record["reviewed_on"])
    return {"rubric_version": "rubric-v1", "rubric_sha256": digest,
            "approval_sha256": hashlib.sha256(canonical(record).encode()).hexdigest()}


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
            if row.get("origin") in SCORER_ORIGINS:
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
                    if row.get("origin") == "hosted_draft" and (
                        not score.reason.strip() or not float(score.score).is_integer()
                        or (score.confidence == 0 and (score.evidence_ids or score.score != 0))
                    ):
                        raise ValueError("invalid hosted score, reason or abstention")
                    if row.get("origin") == "hosted_draft":
                        validate_proposed_score(score)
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
        if row.get("origin") != "hosted_draft" or row.get("review_decision") == "rejected":
            continue
        scores = ScoreResponse.model_validate_json(row["messages"][-1]["content"]).scores
        reviewed_dimensions.update(score.dimension for score in scores if score.confidence > 0 and score.evidence_ids)
        score_levels.update(int(score.score) for score in scores if score.confidence > 0 and score.evidence_ids)
    if reviewed_dimensions != set(DIMENSION_NAMES):
        raise ValueError("evidence-backed scores are required for all six dimensions")
    if score_levels != set(range(6)):
        raise ValueError("scores must cover all 0–5 score levels")
    selected = [row for row in splits["train"] if row.get("origin") == "hosted_draft"]
    if len(selected) < 300:
        raise ValueError("at least 300 hosted draft training scorer examples are required")
    if sum(bool(row.get("hand_checked")) for row in selected) < 60:
        raise ValueError("at least 60 hosted draft training scorers require accepted human review")
    return selected


def validate_hosted_provenance(rows: list[dict], rubric_sha256: str, rubric_text: str | None = None) -> None:
    """Check recorded responses; hashes cannot prove a provider or human identity."""
    from fine_tuning.hosted_labeler import SYSTEM, prompt_rubric, validate_answer

    for row in rows:
        provenance = row.get("provenance")
        if not isinstance(provenance, dict) or provenance.get("rubric_sha256") != rubric_sha256:
            raise ValueError("hosted draft lacks provenance for the approved rubric")
        filename = provenance.get("raw_response_file")
        directory = provenance.get("raw_response_directory")
        version = provenance.get("model_version")
        if (not isinstance(filename, str) or not re.fullmatch(r"\d{6}\.response\.json", filename)
                or not isinstance(directory, str) or not directory
                or not isinstance(version, str) or not version
                or not isinstance(provenance.get("model"), str) or not provenance["model"]
                or provenance.get("split") != "train"):
            raise ValueError("hosted draft provenance is incomplete")
        journal = Path(directory)
        binding = json.loads((journal / "binding.json").read_bytes())
        if any(provenance.get(key) != value for key, value in binding.items()):
            raise ValueError("hosted draft provenance does not match its journal")
        recorded = json.loads((journal / filename.replace(".response.json", ".request.json")).read_bytes())
        payload = recorded.get("payload", {})
        prompts = payload.get("messages", [])
        if (payload.get("model") != version or len(prompts) != 2
                or prompts[0].get("role") != "system"
                or not prompts[0].get("content", "").startswith(SYSTEM)
                or (rubric_text is not None and prompts[0]["content"] != SYSTEM + prompt_rubric(rubric_text))
                or (rubric_text is None and hashlib.sha256(prompts[0]["content"][len(SYSTEM):].encode()).hexdigest() != rubric_sha256)
                or prompts[1] != {"role": "user", "content": row["messages"][1]["content"]}):
            raise ValueError("hosted draft does not match its recorded request")
        raw = (journal / filename).read_bytes()
        if hashlib.sha256(raw).hexdigest() != provenance.get("raw_response_sha256"):
            raise ValueError("hosted draft raw response hash mismatch")
        request = ScoreRequest.model_validate_json(row["messages"][1]["content"])
        original = validate_answer(raw, request, version, check_model=binding.get("provider") != "together")
        if not row.get("hand_checked") and canonical(json.loads(row["messages"][-1]["content"])) != original:
            raise ValueError("unreviewed hosted draft differs from the recorded response")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", required=True, help="1B–3B chat model identifier or local path")
    parser.add_argument("--model-revision", required=True, help="immutable model revision or local artifact version")
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--data-dir", type=Path, default=FT / "data")
    parser.add_argument("--reviews", type=Path, default=FT / "reviews/human.jsonl")
    parser.add_argument("--rubric", type=Path, required=True, help="rubric policy approved for this run")
    parser.add_argument("--rubric-approval", type=Path, required=True, help="human approval JSON bound to the rubric")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--epochs", type=int, default=3)
    parser.add_argument("--learning-rate", type=float, default=2e-4)
    parser.add_argument("--batch-size", type=int, default=1)
    args = parser.parse_args()
    split_paths = {name: args.data_dir / f"{name}.jsonl" for name in ("train", "validation", "test")}
    hashes = {name: hashlib.sha256(path.read_bytes()).hexdigest() for name, path in split_paths.items()}
    review_data = args.reviews.read_bytes()
    rubric_binding = validate_rubric_approval(args.rubric, args.rubric_approval)
    rows = validate_training_data(args.data_dir, args.reviews)
    validate_hosted_provenance(rows, rubric_binding["rubric_sha256"], args.rubric.read_bytes().decode("utf-8"))
    train_rows = [json.loads(line) for line in split_paths["train"].read_text(encoding="utf-8").splitlines()]
    binding = training_review_binding(train_rows, review_data)
    selected = sorted((row["id"], row["content_sha256"]) for row in rows)
    selected_hash = hashlib.sha256(canonical([{"id": key, "content_sha256": digest}
                                               for key, digest in selected]).encode()).hexdigest()
    if (args.reviews.read_bytes() != review_data or
            any(hashlib.sha256(path.read_bytes()).hexdigest() != hashes[name] for name, path in split_paths.items()) or
            validate_rubric_approval(args.rubric, args.rubric_approval) != rubric_binding):
        raise ValueError("training inputs changed while validating")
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
    from fine_tuning.hosted_labeler import SYSTEM, prompt_rubric

    rubric_bytes = args.rubric.read_bytes()
    if hashlib.sha256(rubric_bytes).hexdigest() != rubric_binding["rubric_sha256"]:
        raise ValueError("approved rubric changed before training")
    rubric_text = rubric_bytes.decode("utf-8")
    dataset = Dataset.from_list([{"text": tokenizer.apply_chat_template(
        [{"role": "system", "content": SYSTEM + prompt_rubric(rubric_text)}, *row["messages"][1:]],
        tokenize=False, add_generation_prompt=False)} for row in rows])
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
    (args.output / "run.json").write_text(canonical({
        "model": args.model, "model_revision": args.model_revision, "seed": args.seed,
        "epochs": args.epochs, "batch_size": args.batch_size, "learning_rate": args.learning_rate,
        "lora": {"r": 16, "alpha": 32, "dropout": 0.05, "target_modules": "all-linear"},
        "examples": len(rows), "split_sha256": hashes,
        "reviews_sha256": hashlib.sha256(review_data).hexdigest(),
        "training_review_binding": binding, "selected_training_rows_sha256": selected_hash,
        "rubric_approval": rubric_binding,
        "dependency_versions": versions,
    }) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
