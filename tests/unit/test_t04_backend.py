from services.m1_gateway.routes import RateLimiter
from services.m2_backend.services.backend import BackendService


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
