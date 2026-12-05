from pathlib import Path

from eval.agenticops_eval import evaluate


def test_agenticops_cli_report_is_replayable(tmp_path: Path) -> None:
    report = evaluate(
        Path("tests/eval/replay_cases.json"), tmp_path / "agenticops.json"
    )
    assert report["cases"] == 2
    assert report["passed"] == 2
    assert report["pass_rate"] == 1.0
