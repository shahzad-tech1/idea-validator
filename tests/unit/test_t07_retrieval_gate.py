from pathlib import Path

from eval.retrieval_gate import evaluate


def test_twenty_query_retrieval_gate_measures_citations(tmp_path: Path) -> None:
    result = evaluate(
        Path("eval/retrieval_cases.jsonl"), 0.8, 0.95, tmp_path / "retrieval.json"
    )
    assert result["queries"] == 20
    assert result["recall_at_5"] >= 0.8
    assert result["citation_rate"] >= 0.95
