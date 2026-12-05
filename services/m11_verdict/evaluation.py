"""Deterministic multiclass evaluation helpers for M11 tuning."""

from __future__ import annotations

from collections.abc import Iterable

LABELS = ("GO", "PIVOT", "NO-GO", "INSUFFICIENT EVIDENCE")


def confusion_matrix(expected: Iterable[str], actual: Iterable[str]) -> dict[str, dict[str, int]]:
    matrix = {label: {predicted: 0 for predicted in LABELS} for label in LABELS}
    for truth, prediction in zip(expected, actual, strict=True):
        if truth not in matrix or prediction not in matrix[truth]:
            raise ValueError("unknown verdict label")
        matrix[truth][prediction] += 1
    return matrix


def accuracy(matrix: dict[str, dict[str, int]]) -> float:
    total = sum(sum(row.values()) for row in matrix.values())
    return sum(matrix[label][label] for label in LABELS) / total if total else 0.0


def summary(matrix: dict[str, dict[str, int]]) -> dict[str, object]:
    return {"labels": LABELS, "matrix": matrix, "accuracy": round(accuracy(matrix), 4), "samples": sum(sum(row.values()) for row in matrix.values())}
