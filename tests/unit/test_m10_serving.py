import importlib
import json
import sys
from types import SimpleNamespace

import httpx
import pytest
from fastapi.testclient import TestClient

m10 = importlib.import_module("services.m10-scorer.main")


@pytest.fixture
def client(monkeypatch):
    test_client = TestClient(m10.app)
    monkeypatch.setattr(
        test_client.app.state,
        "local_provider",
        lambda request: response(),
        raising=False,
    )
    monkeypatch.setattr(
        test_client.app.state, "hosted_provider", None, raising=False
    )
    return test_client


def response():
    return {
        "scores": [
            {
                "dimension": name,
                "score": 2,
                "confidence": 0.5,
                "evidence_ids": ["e1"],
                "reason": "Evidence",
                "rubric_version": "r1",
            }
            for name in m10.DIMENSION_NAMES
        ]
    }


def request():
    return {
        "rubric": "r1",
        "idea": "An idea",
        "evidence": [
            {
                "evidence_id": "e1",
                "card_id": "c1",
                "quote": "Evidence",
                "source": "source",
                "url": "https://example.com",
                "retrieved_at": "2026-01-01T00:00:00Z",
            }
        ],
    }


def test_local_response_and_existing_routes(client):
    result = client.post("/score", json=request())
    assert result.status_code == 200
    assert len(result.json()["scores"]) == 6
    assert result.json()["fallback_used"] is False
    assert client.get("/").json()["module"] == "M10"
    assert client.get("/health").status_code == 200
    assert client.get("/ready").status_code == 200


def test_invalid_local_output_retries_then_uses_fallback(client, monkeypatch):
    calls = []

    def local(payload):
        calls.append(payload.idea)
        return "not json"

    monkeypatch.setattr(m10.app.state, "local_provider", local)
    monkeypatch.setattr(
        m10.app.state, "hosted_provider", lambda payload: json.dumps(response())
    )
    result = client.post("/score", json=request())
    assert result.status_code == 200
    assert result.json()["fallback_used"] is True
    assert calls == ["An idea", "An idea"]


def test_local_retry_recovers(client, monkeypatch):
    calls = iter(["invalid", json.dumps(response())])
    monkeypatch.setattr(m10.app.state, "local_provider", lambda payload: next(calls))
    result = client.post("/score", json=request())
    assert result.status_code == 200
    assert result.json()["fallback_used"] is False


@pytest.mark.parametrize(
    "change",
    [
        "unknown_citation",
        "no_citation",
        "out_of_range",
        "empty",
        "missing_dimension",
        "duplicate_dimension",
        "wrong_rubric",
    ],
)
def test_rejects_invalid_fallback(client, monkeypatch, change):
    bad = response()
    if change == "unknown_citation":
        bad["scores"][0]["evidence_ids"] = ["unknown"]
    elif change == "no_citation":
        bad["scores"][0]["evidence_ids"] = []
    elif change == "out_of_range":
        bad["scores"][0]["score"] = 9
    elif change == "empty":
        bad["scores"] = []
    elif change == "missing_dimension":
        bad["scores"].pop()
    elif change == "duplicate_dimension":
        bad["scores"][-1]["dimension"] = bad["scores"][0]["dimension"]
    else:
        bad["scores"][0]["rubric_version"] = "wrong"
    monkeypatch.setattr(m10.app.state, "local_provider", lambda payload: bad)
    monkeypatch.setattr(m10.app.state, "hosted_provider", lambda payload: bad)
    assert client.post("/score", json=request()).status_code == 503


def test_unconfigured_providers_and_invalid_request(client, monkeypatch):
    monkeypatch.setattr(m10.app.state, "local_provider", m10.LocalModel(None))
    assert client.post("/score", json=request()).status_code == 503
    assert client.post("/score", json={}).status_code == 422
    assert client.get("/ready").status_code == 503


def test_readiness_requires_local_model_artifacts_or_hosted_fallback(
    client, tmp_path, monkeypatch
):
    model_dir = tmp_path / "model"
    model_dir.mkdir()
    (model_dir / "config.json").write_text("{}", encoding="utf-8")
    monkeypatch.setattr(m10.app.state, "local_provider", m10.LocalModel(str(model_dir)))
    monkeypatch.setattr(m10.app.state, "hosted_provider", None)
    assert client.get("/ready").status_code == 503

    (model_dir / "model.safetensors").write_bytes(b"fixture")
    assert client.get("/ready").status_code == 200

    monkeypatch.setattr(m10.app.state, "local_provider", m10.LocalModel(None))
    monkeypatch.setattr(m10.app.state, "hosted_provider", lambda payload: response())
    assert client.get("/ready").status_code == 200


def test_local_loader_uses_only_local_files(tmp_path, monkeypatch):
    calls = []

    class Loader:
        @staticmethod
        def from_pretrained(path, **kwargs):
            calls.append((path, kwargs))
            return SimpleNamespace(eval=lambda: None)

    monkeypatch.setitem(
        sys.modules,
        "transformers",
        SimpleNamespace(AutoTokenizer=Loader, AutoModelForCausalLM=Loader),
    )
    model = m10.LocalModel(str(tmp_path))
    model._load()
    assert len(calls) == 2
    assert calls[0][1] == {"local_files_only": True}
    assert calls[1][1] == {"local_files_only": True, "use_kernels": False}


def test_lora_adapter_without_tokenizer_uses_base_tokenizer(tmp_path, monkeypatch):
    base = tmp_path / "base"
    adapter = tmp_path / "adapter"
    base.mkdir()
    adapter.mkdir()
    calls = []

    class Loader:
        @staticmethod
        def from_pretrained(path, **kwargs):
            calls.append((str(path), kwargs))
            return SimpleNamespace(eval=lambda: None)

    monkeypatch.setitem(
        sys.modules,
        "transformers",
        SimpleNamespace(AutoTokenizer=Loader, AutoModelForCausalLM=Loader),
    )
    monkeypatch.setitem(
        sys.modules,
        "peft",
        SimpleNamespace(
            PeftModel=SimpleNamespace(
                from_pretrained=lambda model, path, **kwargs: model
            )
        ),
    )
    m10.LocalModel(str(base), str(adapter))._load()

    assert calls[0][0] == str(base)
    assert calls[1][0] == str(base)


def test_lora_adapter_tokenizer_is_used_when_present(tmp_path, monkeypatch):
    base = tmp_path / "base"
    adapter = tmp_path / "adapter"
    base.mkdir()
    adapter.mkdir()
    (adapter / "tokenizer.json").write_text("{}", encoding="utf-8")
    calls = []

    class Loader:
        @staticmethod
        def from_pretrained(path, **kwargs):
            calls.append(str(path))
            return SimpleNamespace(eval=lambda: None)

    monkeypatch.setitem(
        sys.modules,
        "transformers",
        SimpleNamespace(AutoTokenizer=Loader, AutoModelForCausalLM=Loader),
    )
    monkeypatch.setitem(
        sys.modules,
        "peft",
        SimpleNamespace(
            PeftModel=SimpleNamespace(
                from_pretrained=lambda model, path, **kwargs: model
            )
        ),
    )
    m10.LocalModel(str(base), str(adapter))._load()

    assert calls == [str(adapter), str(base)]


def test_configured_hosted_http_fallback(client, monkeypatch):
    monkeypatch.setenv("M10_HOSTED_URL", "https://provider.example/v1/chat/completions")
    monkeypatch.setenv("M10_HOSTED_MODEL", "fixture-model")
    monkeypatch.setenv("M10_HOSTED_API_KEY", "fixture-key")
    captured = []

    def handler(http_request):
        captured.append(http_request)
        return httpx.Response(
            200, json={"choices": [{"message": {"content": json.dumps(response())}}]}
        )

    transport = httpx.MockTransport(handler)

    def post(url, **kwargs):
        with httpx.Client(transport=transport) as mocked:
            return mocked.post(url, **kwargs)

    monkeypatch.setattr(m10.httpx, "post", post)
    monkeypatch.setattr(m10.app.state, "local_provider", lambda payload: "invalid")
    monkeypatch.setattr(
        m10.app.state, "hosted_provider", m10.configured_hosted_provider()
    )
    result = client.post("/score", json=request())
    assert result.status_code == 200
    assert result.json()["fallback_used"] is True
    assert len(captured) == 1
    assert captured[0].headers["authorization"] == "Bearer fixture-key"
    body = json.loads(captured[0].content)
    assert body["model"] == "fixture-model"
    assert json.loads(body["messages"][1]["content"])["rubric"] == "r1"


@pytest.mark.parametrize("failure", ["http", "malformed", "invalid_scores"])
def test_hosted_http_failure_returns_503(client, monkeypatch, failure):
    def handler(http_request):
        if failure == "http":
            return httpx.Response(503)
        if failure == "malformed":
            return httpx.Response(200, json={"choices": []})
        return httpx.Response(200, json={"choices": [{"message": {"content": "{}"}}]})

    def post(url, **kwargs):
        with httpx.Client(transport=httpx.MockTransport(handler)) as mocked:
            return mocked.post(url, **kwargs)

    monkeypatch.setattr(m10.httpx, "post", post)
    monkeypatch.setattr(m10.app.state, "local_provider", lambda payload: "invalid")
    monkeypatch.setattr(
        m10.app.state,
        "hosted_provider",
        m10.HostedModel("https://provider.example", "model", "key"),
    )
    assert client.post("/score", json=request()).status_code == 503


def test_hosted_configuration_requires_all_values(monkeypatch):
    for name in ("M10_HOSTED_URL", "M10_HOSTED_MODEL", "M10_HOSTED_API_KEY"):
        monkeypatch.delenv(name, raising=False)
    assert m10.configured_hosted_provider() is None
    monkeypatch.setenv("M10_HOSTED_URL", "https://provider.example")
    monkeypatch.setenv("M10_HOSTED_MODEL", "model")
    assert m10.configured_hosted_provider() is None
