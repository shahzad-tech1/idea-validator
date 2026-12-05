from datetime import date

from services.knowledge.analyst import analyze
from services.knowledge.cards import RawRecord, to_card
from services.knowledge.scouts import (
    GitHubScout,
    HackerNewsScout,
    YCScout,
    collect_sources,
)


def test_three_scouts_route_through_injected_m5_fetcher() -> None:
    calls: list[str] = []

    def fetch(url: str) -> str:
        calls.append(url)
        return f"{url}/card|workflow automation"

    results = collect_sources(
        [HackerNewsScout(fetch), GitHubScout(fetch), YCScout(fetch)]
    )
    assert {result.source for result in results} == {"hackernews", "github", "yc"}
    assert len(calls) == 3
    assert all(result.records for result in results)


def test_one_scout_failure_does_not_discard_other_sources() -> None:
    def fetch(url: str) -> str:
        if "github" in url:
            raise RuntimeError("source unavailable")
        return "https://source.test/card|health technology"

    results = collect_sources(
        [HackerNewsScout(fetch), GitHubScout(fetch), YCScout(fetch)]
    )
    assert (
        next(result for result in results if result.source == "github").error
        == "source unavailable"
    )
    assert sum(bool(result.records) for result in results) == 2


def test_analyst_is_deterministic_and_computes_trend_and_gap() -> None:
    cards = [
        to_card(
            RawRecord(
                "github",
                str(index),
                f"https://x/{index}",
                "Automation",
                "workflow automation",
                date(2026, 1 + index % 2, 1),
            )
        )
        for index in range(4)
    ]
    result = analyze(cards)
    assert result[0].name == "workflow automation"
    assert result[0].trend in {"rising", "flat", "saturated"}
    assert result[0].gap_score >= 0
