from pathlib import Path

from services.agentic.replay import evaluate_replays, load_replay_cases


def test_replay_evaluation_reports_exact_behavior_and_mismatch() -> None:
    cases = load_replay_cases(Path("tests/eval/replay_cases.json"))

    results = evaluate_replays(
        cases, lambda payload: [{"event": "score", "value": payload["value"] * 2}]
    )
    assert [result.passed for result in results] == [True, True]
    assert all(result.mismatch_index is None for result in results)

    mismatch = evaluate_replays(
        [cases[0]], lambda _: [{"event": "score", "value": 99}]
    )[0]
    assert mismatch.passed is False
    assert mismatch.mismatch_index == 0
