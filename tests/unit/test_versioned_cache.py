from __future__ import annotations

from services.m2_backend.cache import VersionedCache, retrieval_key, verdict_key


class FakeRedis:
    def __init__(self) -> None:
        self.values: dict[str, str] = {}
        self.ttls: dict[str, int] = {}

    def get(self, key: str) -> str | None:
        return self.values.get(key)

    def setex(self, key: str, ttl_seconds: int, value: str) -> None:
        self.values[key] = value
        self.ttls[key] = ttl_seconds


def test_verdict_key_contains_both_versions() -> None:
    assert verdict_key("abc", 3, "2026-12") == "verdict:abc:profile_v3:rubric_v2026-12"


def test_retrieval_key_is_versioned_and_hashed() -> None:
    key = retrieval_key("query", "goal=startup", "kb-4")
    assert key.startswith("retrieval:")
    assert ":filters_" in key
    assert key.endswith(":kb_vkb-4")


def test_cache_miss_then_hit_is_observable() -> None:
    cache = VersionedCache(FakeRedis(), default_ttl_seconds=120)
    miss = cache.get_verdict("idea", 1, "r1")
    assert miss.value is None
    assert miss.cache_hit is False

    cache.set_verdict("idea", 1, "r1", {"verdict": "GO"})
    hit = cache.get_verdict("idea", 1, "r1")
    assert hit.value == {"verdict": "GO"}
    assert hit.cache_hit is True


def test_version_change_cannot_read_stale_verdict() -> None:
    redis = FakeRedis()
    cache = VersionedCache(redis)
    cache.set_verdict("idea", 1, "r1", {"verdict": "GO"})
    assert cache.get_verdict("idea", 2, "r1").cache_hit is False
    assert cache.get_verdict("idea", 1, "r2").cache_hit is False
