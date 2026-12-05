"""Versioned Redis cache helpers with explicit hit/miss telemetry."""

from __future__ import annotations

import json
from dataclasses import dataclass
from hashlib import sha256
from typing import Any, Protocol


class RedisLike(Protocol):
    def get(self, key: str) -> bytes | str | None: ...
    def setex(self, key: str, ttl_seconds: int, value: str) -> Any: ...


@dataclass(frozen=True)
class CacheLookup:
    """A cache result whose telemetry flag can be forwarded to M1/M13."""

    value: dict[str, Any] | None
    cache_hit: bool


def digest(value: str) -> str:
    return sha256(value.encode("utf-8")).hexdigest()


def verdict_key(idea_hash: str, profile_version: int, rubric_version: str) -> str:
    return f"verdict:{idea_hash}:profile_v{profile_version}:rubric_v{rubric_version}"


def retrieval_key(query: str, filters: str, kb_version: str) -> str:
    return f"retrieval:{digest(query)}:filters_{digest(filters)}:kb_v{kb_version}"


class VersionedCache:
    """Small synchronous adapter; async Redis can be wrapped by the service layer."""

    def __init__(self, client: RedisLike, default_ttl_seconds: int = 900) -> None:
        if default_ttl_seconds <= 0:
            raise ValueError("default_ttl_seconds must be positive")
        self.client = client
        self.default_ttl_seconds = default_ttl_seconds

    def get_verdict(self, idea_hash: str, profile_version: int, rubric_version: str) -> CacheLookup:
        key = verdict_key(idea_hash, profile_version, rubric_version)
        raw = self.client.get(key)
        if raw is None:
            return CacheLookup(value=None, cache_hit=False)
        if isinstance(raw, bytes):
            raw = raw.decode("utf-8")
        return CacheLookup(value=json.loads(raw), cache_hit=True)

    def set_verdict(
        self,
        idea_hash: str,
        profile_version: int,
        rubric_version: str,
        value: dict[str, Any],
        ttl_seconds: int | None = None,
    ) -> str:
        key = verdict_key(idea_hash, profile_version, rubric_version)
        self.client.setex(key, ttl_seconds or self.default_ttl_seconds, json.dumps(value, separators=(",", ":")))
        return key
