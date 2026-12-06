"""M5 sole internet-exit policy and safe response handling."""

from __future__ import annotations

import ipaddress
import re
from collections import defaultdict, deque
from collections.abc import Callable
from dataclasses import dataclass
from time import monotonic
from urllib.parse import urlparse


@dataclass(frozen=True)
class ToolResponse:
    url: str
    status_code: int
    body: str
    cached: bool = False


class ToolLayer:
    def __init__(
        self,
        allowed_domains: set[str],
        *,
        max_requests_per_domain: int = 30,
        window_seconds: int = 60,
        robots_allowed: Callable[[str], bool] | None = None,
    ) -> None:
        self.allowed_domains = {domain.lower() for domain in allowed_domains}
        self.max_requests = max_requests_per_domain
        self.window_seconds = window_seconds
        self.robots_allowed = robots_allowed or (lambda url: True)
        self._requests: dict[str, deque[float]] = defaultdict(deque)
        self._cache: dict[str, ToolResponse] = {}

    def _domain(self, url: str) -> str:
        parsed = urlparse(url)
        if parsed.scheme not in {"http", "https"} or not parsed.hostname:
            raise ValueError("only absolute HTTP(S) URLs are allowed")
        domain = parsed.hostname.lower()
        if domain in {"localhost", "localhost.localdomain"}:
            raise PermissionError("private and local hosts are not allowed")
        try:
            if (
                ipaddress.ip_address(domain).is_private
                or ipaddress.ip_address(domain).is_loopback
            ):
                raise PermissionError("private and local hosts are not allowed")
        except ValueError:
            pass
        return domain

    def _allow_rate(self, domain: str) -> bool:
        now = monotonic()
        requests = self._requests[domain]
        while requests and now - requests[0] >= self.window_seconds:
            requests.popleft()
        if len(requests) >= self.max_requests:
            return False
        requests.append(now)
        return True

    @staticmethod
    def sanitize(text: str) -> str:
        patterns = (
            r"ignore\s+(?:all\s+)?previous instructions",
            r"system\s+prompt",
            r"developer\s+message",
        )
        for pattern in patterns:
            text = re.sub(
                pattern, "[removed-untrusted-instruction]", text, flags=re.IGNORECASE
            )
        return text

    def fetch(
        self, url: str, transport: Callable[[str], tuple[int, str]]
    ) -> ToolResponse:
        domain = self._domain(url)
        if domain not in self.allowed_domains:
            raise PermissionError(f"domain not in allow-list: {domain}")
        if url in self._cache:
            return ToolResponse(
                url, self._cache[url].status_code, self._cache[url].body, True
            )
        if not self.robots_allowed(url):
            raise PermissionError("robots.txt disallows this URL")
        if not self._allow_rate(domain):
            raise RuntimeError(f"rate limit exceeded for {domain}")
        status_code, body = transport(url)
        response = ToolResponse(url, status_code, self.sanitize(body))
        if status_code == 200:
            self._cache[url] = response
        return response
