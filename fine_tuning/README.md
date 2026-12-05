# Fine-tuning layout

T06 adds dataset preparation, training, evaluation, and model-import scripts here. Large model weights are never committed.

The reproducible dataset contract is implemented by `dataset.py` and
`prepare_dataset.py`:

```bash
python fine_tuning/prepare_dataset.py --output fine_tuning/data/train.jsonl
```

It produces 300 deterministic JSONL examples, including 60 marked
`hand_checked`. `compare.py` only records metrics observed from actual base,
fine-tuned, and hosted runs; it does not invent scores or require model
weights in Git.
