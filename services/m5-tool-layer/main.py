"""M5 — Tool Layer (sole internet exit, allow-list, rate-limit, sanitizer)."""
import ipaddress
import os
import socket
import sys
from datetime import UTC, datetime
from urllib.parse import urlsplit
from urllib.robotparser import RobotFileParser

import httpx

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))


from fastapi import HTTPException
from shared.app_factory import create_app
from shared.schemas import FetchRequest, FetchResponse

from services.knowledge.tool_layer import ToolLayer

app = create_app("M5 Tool Layer", version="0.1.0")

ALLOWED_DOMAINS: set[str] = set()  # populated from config at startup
ALLOWED_DOMAINS.update(filter(None, os.getenv("M5_ALLOWED_DOMAINS", "").split(",")))
policy = ToolLayer(ALLOWED_DOMAINS)


def missing_api_robots(response: httpx.Response, hostname: str | None) -> bool:
    """Stack Exchange encodes an absent route as a JSON 404 with HTTP 400."""
    if hostname != "api.stackexchange.com" or response.status_code != 400:
        return False
    try:
        payload = response.json()
    except ValueError:
        return False
    return isinstance(payload, dict) and payload.get("error_id") == 404 and payload.get("error_name") == "no_method"


def transport(url: str) -> tuple[int, str]:
    parsed = urlsplit(url)
    if parsed.scheme != "https" or parsed.port not in (None, 443) or parsed.username or parsed.password:
        raise PermissionError("Only public HTTPS endpoints on port 443 are allowed")
    for address in socket.getaddrinfo(parsed.hostname, 443, type=socket.SOCK_STREAM):
        if not ipaddress.ip_address(address[4][0]).is_global:
            raise PermissionError("Source resolves to a non-public address")
    headers = {"User-Agent": "IdeaValidatorResearch/1.0"}
    with httpx.Client(timeout=10, follow_redirects=False, trust_env=False) as client:
        robots_url = f"https://{parsed.netloc}/robots.txt"
        robots = client.get(robots_url, headers=headers)
        if robots.status_code == 200:
            rules = RobotFileParser()
            rules.parse(robots.text.splitlines())
            if not rules.can_fetch(headers["User-Agent"], url):
                raise PermissionError("Source robots policy disallows this URL")
        elif robots.status_code not in (404, 410) and not missing_api_robots(robots, parsed.hostname):
            raise PermissionError("Source robots policy could not be verified")
        with client.stream("GET", url, headers=headers) as response:
            chunks = bytearray()
            for chunk in response.iter_bytes():
                chunks.extend(chunk)
                if len(chunks) > 2_000_000:
                    raise ValueError("Source response exceeds 2 MB")
            return response.status_code, chunks.decode("utf-8")


@app.post("/fetch", response_model=FetchResponse)
def fetch(request: FetchRequest):
    """Sole external internet exit. Domain allow-list enforced here."""
    if request.method != "GET" or request.headers or request.body:
        raise HTTPException(422, "Public evidence collection supports plain GET only")
    try:
        result = policy.fetch(request.url, transport)
        return FetchResponse(url=result.url, status_code=result.status_code,
                             body=result.body, cached=result.cached, fetched_at=datetime.now(UTC))
    except PermissionError as error:
        raise HTTPException(403, str(error)) from error
    except RuntimeError as error:
        raise HTTPException(429, str(error)) from error
    except (httpx.HTTPError, ValueError, OSError) as error:
        raise HTTPException(502, "Public evidence request failed") from error


@app.get("/")
async def root():
    return {"module": "M5", "description": "Tool Layer — sole internet exit"}
