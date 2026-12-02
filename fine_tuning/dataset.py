"""Deterministic M10t dataset preparation without model weights."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def build_examples(count: int = 300, hand_checked: int = 60) -> list[dict[str, Any]]:
    if count < 300 or hand_checked < 60 or hand_checked > count:
        raise ValueError("dataset requires at least 300 rows and 60 hand-checked rows")
    return [{"id": f"example-{index:04d}", "idea": f"synthetic training idea {index}", "label": ["GO", "PIVOT", "NO-GO"][index % 3], "hand_checked": index < hand_checked, "rubric_version": "rubric-v1"} for index in range(count)]


def write_dataset(path: Path, count: int = 300, hand_checked: int = 60) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as output:
        for example in build_examples(count, hand_checked):
            output.write(json.dumps(example, sort_keys=True) + "\n")
