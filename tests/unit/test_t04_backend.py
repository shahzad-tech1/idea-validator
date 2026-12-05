import pytest

from services.m1_gateway.routes import RateLimiter
from services.m2_backend.services.backend import BackendService


@pytest.mark.parametrize(
    "secret", [None, "", "   ", "local-development-only", "changeme", "x" * 31]
)
def test_production_rejects_missing_or_weak_secret(monkeypatch, secret) -> None:
    monkeypatch.setenv("APP_ENV", " Production ")
    monkeypatch.delenv("API_TOKEN_SECRET", raising=False)
    if secret is not None:
        monkeypatch.setenv("API_TOKEN_SECRET", secret)
    with pytest.raises(RuntimeError, match="API_TOKEN_SECRET"):
        BackendService()


def test_production_accepts_configured_secret_and_local_default(monkeypatch) -> None:
    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.setenv("API_TOKEN_SECRET", "a-secure-random-value-12345678901234567890")
    service = BackendService()
    account = service.register("production@example.com", "correct horse")
    assert service.authenticate(account.token) == account.user_id
    monkeypatch.setenv("APP_ENV", "development")
    monkeypatch.delenv("API_TOKEN_SECRET")
    assert BackendService().secret == b"local-development-only"


def test_password_authentication_and_invalid_password() -> None:
    service = BackendService(secret="test-secret")
    created = service.register("user@example.com", "correct horse")
    assert service.authenticate(created.token) == created.user_id
    assert service.login("user@example.com", "correct horse").user_id == created.user_id
    try:
        service.login("user@example.com", "wrong password")
    except ValueError as error:
        assert str(error) == "invalid email or password"
    else:
        raise AssertionError("invalid password was accepted")


def test_rate_limiter_returns_false_after_limit() -> None:
    limiter = RateLimiter(limit=2, window_seconds=60)
    assert limiter.allow("client") is True
    assert limiter.allow("client") is True
    assert limiter.allow("client") is False
    assert limiter.allow("other-client") is True
