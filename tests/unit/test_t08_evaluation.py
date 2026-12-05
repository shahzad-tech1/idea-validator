from services.m11_verdict.evaluation import confusion_matrix, summary


def test_confusion_matrix_and_accuracy_are_deterministic() -> None:
    matrix = confusion_matrix(["GO", "PIVOT", "NO-GO"], ["GO", "GO", "NO-GO"])
    assert matrix["PIVOT"]["GO"] == 1
    assert summary(matrix)["accuracy"] == 0.6667
