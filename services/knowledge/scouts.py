"""M4 source adapters that can access the network only through M5."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from datetime import date

from .cards import RawRecord

Fetch = Callable[[str], str]


@dataclass(frozen=True)
class ScoutResult:
    source: str
    records: tuple[RawRecord, ...]
    error: str | None = None


class Scout:
    source: str
    endpoint: str

    def __init__(self, fetch: Fetch) -> None:
        self.fetch = fetch

    def collect(self) -> ScoutResult:
        try:
            rows = self.fetch(self.endpoint).splitlines()
            records = tuple(RawRecord(self.source, f"{self.source}-{index}", row.split("|", 1)[0], row.split("|", 1)[0], row.split("|", 1)[-1], date(2026, 1, 1)) for index, row in enumerate(rows) if row.strip())
            return ScoutResult(self.source, records)
        except (RuntimeError, ValueError, KeyError) as error:
            return ScoutResult(self.source, (), str(error))


class HackerNewsScout(Scout):
    source = "hackernews"
    endpoint = "https://news.ycombinator.com/"


class GitHubScout(Scout):
    source = "github"
    endpoint = "https://api.github.com/search/repositories"


class YCScout(Scout):
    source = "yc"
    endpoint = "https://www.ycombinator.com/companies"


def collect_sources(scouts: list[Scout]) -> tuple[ScoutResult, ...]:
    return tuple(scout.collect() for scout in scouts)
