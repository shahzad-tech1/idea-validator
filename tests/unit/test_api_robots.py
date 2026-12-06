import importlib.util
from pathlib import Path

import httpx
import pytest

spec = importlib.util.spec_from_file_location("m5_robots_runtime", Path(__file__).resolve().parents[2] / "services/m5-tool-layer/main.py")
assert spec and spec.loader
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


@pytest.mark.parametrize("host,status,payload,expected", [
    ("api.stackexchange.com", 400, {"error_id": 404, "error_name": "no_method"}, True),
    ("api.stackexchange.com", 403, {"error_id": 404, "error_name": "no_method"}, False),
    ("other.example", 400, {"error_id": 404, "error_name": "no_method"}, False),
    ("api.stackexchange.com", 400, {"error_id": 403, "error_name": "access_denied"}, False),
    ("api.stackexchange.com", 400, [], False),
])
def test_only_exact_official_missing_route_is_recognized(host, status, payload, expected):
    assert module.missing_api_robots(httpx.Response(status, json=payload), host) is expected


def test_invalid_json_is_not_treated_as_missing():
    assert not module.missing_api_robots(httpx.Response(400, text="denied"), "api.stackexchange.com")
