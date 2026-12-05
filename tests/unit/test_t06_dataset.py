from fine_tuning.dataset import build_examples


def test_finetuning_dataset_meets_minimum_and_is_deterministic() -> None:
    first = build_examples()
    second = build_examples()
    assert first == second
    assert len(first) == 300
    assert sum(example["hand_checked"] for example in first) == 60
