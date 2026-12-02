"""Explicit synthetic fixture used only for deterministic local evaluation."""

from .cards import CardStore, RawRecord


def evaluation_fixture() -> CardStore:
    store = CardStore()
    sources = ("hackernews", "github", "yc")
    text = "workflow automation student teams software product tools build research idea"
    records = [RawRecord(sources[index % 3], str(index), f"https://fixture.test/{sources[index % 3]}/{index}", f"Workflow automation {index}", text) for index in range(1500)]
    store.ingest(records)
    return store
