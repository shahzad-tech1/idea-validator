"""Public M1 routes; all business work is delegated to BackendService."""

from __future__ import annotations

import asyncio
import json
import os
import time
from collections import defaultdict, deque
from collections.abc import AsyncIterator
from pathlib import Path
from uuid import UUID

import httpx
from fastapi import (
    APIRouter,
    BackgroundTasks,
    Depends,
    Header,
    HTTPException,
    Request,
    status,
)
from fastapi.responses import StreamingResponse

from services.agentic.guardrails import inspect_untrusted_text
from services.m2_backend.repositories.sql import SqlRepository, VersionConflict
from services.m2_backend.services.backend import BackendService, token_secret
from services.shared.schemas import (
    AuthCredentials,
    AuthResponse,
    ChallengeRequest,
    IdeaHistory,
    IdeaRevision,
    ProfileUpdate,
    RunAnswer,
    RunDecision,
    RunResponse,
    StudentProfile,
    WhatIfRequest,
    WorkflowRequest,
)


class RateLimiter:
    def __init__(self, limit: int = 60, window_seconds: int = 60) -> None:
        self.limit = limit
        self.window_seconds = window_seconds
        self._requests: dict[str, deque[float]] = defaultdict(deque)

    def allow(self, identity: str) -> bool:
        now = time.monotonic()
        requests = self._requests[identity]
        while requests and now - requests[0] >= self.window_seconds:
            requests.popleft()
        if len(requests) >= self.limit:
            return False
        requests.append(now)
        return True


database_url = os.getenv("DATABASE_URL")
if not database_url and os.getenv("APP_ENV", "").strip().lower() == "production":
    raise RuntimeError("DATABASE_URL is required in production")
local_dir = Path.cwd() if os.access(Path.cwd(), os.W_OK) else Path.home()
configured_secret = token_secret()
service = BackendService(SqlRepository(database_url or f"sqlite:///{local_dir.as_posix()}/idea-validator.sqlite"), secret=configured_secret)
limiter = RateLimiter()
router = APIRouter()


def _error(code: str, message: str, http_status: int = status.HTTP_400_BAD_REQUEST) -> HTTPException:
    return HTTPException(status_code=http_status, detail={"code": code, "message": message})


async def rate_limit(request: Request) -> None:
    identity = request.client.host if request.client else "unknown"
    if not limiter.allow(identity):
        raise _error("rate_limit_exceeded", "too many requests", status.HTTP_429_TOO_MANY_REQUESTS)


def current_user(authorization: str | None = Header(default=None)) -> str:
    if not authorization or not authorization.startswith("Bearer "):
        raise _error("authentication_required", "Bearer token required", status.HTTP_401_UNAUTHORIZED)
    try:
        return service.authenticate(authorization[7:])
    except ValueError as exc:
        raise _error("invalid_token", str(exc), status.HTTP_401_UNAUTHORIZED) from exc


@router.post("/auth/register", response_model=AuthResponse, dependencies=[Depends(rate_limit)], status_code=201)
async def register(credentials: AuthCredentials) -> AuthResponse:
    try:
        return service.register(credentials.email, credentials.password)
    except ValueError as exc:
        raise _error("registration_failed", str(exc), status.HTTP_409_CONFLICT) from exc


@router.post("/auth/login", response_model=AuthResponse, dependencies=[Depends(rate_limit)])
async def login(credentials: AuthCredentials) -> AuthResponse:
    try:
        return service.login(credentials.email, credentials.password)
    except ValueError as exc:
        raise _error("authentication_failed", str(exc), status.HTTP_401_UNAUTHORIZED) from exc


@router.get("/profile", response_model=StudentProfile)
async def get_profile(user_id: str = Depends(current_user)) -> StudentProfile:
    return service.profile(user_id)


@router.put("/profile", response_model=StudentProfile)
async def update_profile(update: ProfileUpdate, user_id: str = Depends(current_user)) -> StudentProfile:
    return service.update_profile(user_id, update)


@router.post("/discover", response_model=RunResponse, status_code=202)
async def discover(request: WorkflowRequest, background: BackgroundTasks, user_id: str = Depends(current_user)) -> RunResponse:
    return _start_workflow("discover", request, user_id, background)


@router.post("/validate", response_model=RunResponse, status_code=202)
async def validate(request: WorkflowRequest, background: BackgroundTasks, user_id: str = Depends(current_user)) -> RunResponse:
    return _start_workflow("validate", request, user_id, background)


def _start_workflow(kind, request, user_id, background):
    canonical = _canonical_workflow_request(request, user_id).model_copy(deep=True)
    query = (canonical.idea or canonical.niche_wish) if kind == "validate" else canonical.niche_wish
    if not query or not query.strip():
        raise _error("workflow_input_required", "Enter an idea or niche before starting", 422)
    run = service.start_run(user_id, kind, canonical)
    background.add_task(service.execute_run, run.run_id, canonical)
    return run.model_copy(deep=True)


def _canonical_workflow_request(request: WorkflowRequest, user_id: str) -> WorkflowRequest:
    stored = service.profile(user_id)
    if str(request.profile.user_id) != user_id:
        raise _error("profile_not_owned", "workflow profile does not belong to this user", status.HTTP_403_FORBIDDEN)
    if request.profile.profile_version != stored.profile_version:
        raise _error("profile_stale", "workflow profile version is stale", status.HTTP_409_CONFLICT)
    # Approvals are granted only through /runs/{id}/approve, never by the start request.
    return request.model_copy(update={"profile": stored, "approved_operations": []})


def _owned_run(run_id: str, user_id: str) -> RunResponse:
    run = service.repository.runs.get(run_id)
    if not run:
        raise _error("run_not_found", "run does not exist", status.HTTP_404_NOT_FOUND)
    if service.repository.run_owner(run_id) != user_id:
        raise _error("run_not_owned", "run does not belong to this user", status.HTTP_403_FORBIDDEN)
    if run.profile_version != service.profile(user_id).profile_version:
        raise _error("run_stale", "run belongs to an older profile version", status.HTTP_409_CONFLICT)
    return run


@router.get("/runs/{run_id}", response_model=RunResponse)
async def get_run(run_id: str, user_id: str = Depends(current_user)) -> RunResponse:
    return _owned_run(run_id, user_id)


@router.get("/runs/{run_id}/events")
async def run_events(run_id: str, user_id: str = Depends(current_user)) -> StreamingResponse:
    _owned_run(run_id, user_id)

    async def stream() -> AsyncIterator[str]:
        cursor = 0
        while True:
            events = service.repository.events.get(run_id, [])
            for event in events[cursor:]:
                yield f"event: {event['event']}\ndata: {json.dumps(event)}\n\n"
            cursor = len(events)
            if service.repository.runs[run_id].status in ("completed", "failed", "declined"):
                break
            await asyncio.sleep(0.2)

    return StreamingResponse(stream(), media_type="text/event-stream")


def _gateway_event(run: RunResponse, name: str, message: str) -> None:
    service.repository.event(run.run_id, {"event": name, "run_id": run.run_id, "step_id": service._last_step(run.run_id) + 1,
                                          "agent": "gateway", "status": run.status, "cost_usd": 0.0, "message": message})


@router.post("/runs/{run_id}/answer", response_model=RunResponse)
async def answer(run_id: str, payload: RunAnswer, background: BackgroundTasks,
                 user_id: str = Depends(current_user)) -> RunResponse:
    run = _owned_run(run_id, user_id)
    if run.status in ("completed", "failed", "declined"):
        raise _error("run_terminal", "This run has already finished", 409)
    text = payload.answer.strip()
    if not text or not inspect_untrusted_text(text).supported:
        raise _error("invalid_answer", "The answer failed input validation", 422)
    if run.status != "awaiting_input":
        _gateway_event(run, "answer", text)
        return run
    try:
        resumed = service.resume_request(run_id, answer=text)
    except LookupError as exc:
        raise _error("run_context_lost", str(exc), 409) from exc
    run.status, run.pending = "running", None
    _gateway_event(run, "answer", "Clarification received; resuming validation")
    background.add_task(service.execute_run, run_id, resumed)
    return run.model_copy(deep=True)


@router.post("/runs/{run_id}/approve", response_model=RunResponse)
async def approve(run_id: str, payload: RunDecision, background: BackgroundTasks,
                  user_id: str = Depends(current_user)) -> RunResponse:
    run = _owned_run(run_id, user_id)
    if run.status != "awaiting_approval":
        raise _error("approval_not_pending", "This run is not awaiting approval", 409)
    operation = (run.pending or {}).get("operation", "scouting")
    if payload.decision == "decline":
        service.paused_requests.pop(run_id, None)
        run.status, run.pending = "declined", None
        _gateway_event(run, "approval", f"User declined {operation}")
        return run.model_copy(deep=True)
    try:
        resumed = service.resume_request(run_id, approve=operation)
    except LookupError as exc:
        raise _error("run_context_lost", str(exc), 409) from exc
    run.status, run.pending = "running", None
    _gateway_event(run, "approval", f"User approved {operation}; resuming")
    background.add_task(service.execute_run, run_id, resumed)
    return run.model_copy(deep=True)


@router.get("/ideas")
async def ideas(user_id: str = Depends(current_user)) -> dict[str, object]:
    items = service.repository.ideas(user_id)
    return {"items": items, "total": len(items)}


@router.get("/ideas/{idea_id}/versions")
async def idea_versions(idea_id: UUID, user_id: str = Depends(current_user)) -> IdeaHistory:
    try:
        return service.repository.history(user_id, idea_id)
    except LookupError as exc:
        raise _error("idea_not_found", str(exc), 404) from exc


async def _revise(user_id: str, idea_id: UUID, change: ChallengeRequest | WhatIfRequest) -> IdeaRevision:
    try:
        return await service.revise(user_id, idea_id, change)
    except LookupError as exc:
        raise _error("idea_not_found", str(exc), 404) from exc
    except VersionConflict as exc:
        raise _error("version_conflict", str(exc), 409) from exc
    except ValueError as exc:
        raise _error("invalid_change", str(exc), 422) from exc
    except httpx.HTTPError as exc:
        raise _error("verdict_unavailable", "The verdict service could not evaluate this change.", 502) from exc


@router.post("/ideas/{idea_id}/challenge", status_code=201)
async def challenge(idea_id: UUID, change: ChallengeRequest, user_id: str = Depends(current_user)) -> IdeaRevision:
    return await _revise(user_id, idea_id, change)


@router.post("/ideas/{idea_id}/whatif", status_code=201)
async def what_if(idea_id: UUID, change: WhatIfRequest, user_id: str = Depends(current_user)) -> IdeaRevision:
    return await _revise(user_id, idea_id, change)


@router.get("/compare")
async def compare(user_id: str = Depends(current_user), idea_ids: str = "") -> dict[str, object]:
    try:
        ids = [UUID(item.strip()) for item in idea_ids.split(",")]
        if len(ids) < 2 or len(set(ids)) != len(ids):
            raise ValueError
        return service.repository.compare(user_id, ids)
    except ValueError as exc:
        raise _error("invalid_comparison", "Select at least two distinct ideas.", 422) from exc
    except LookupError as exc:
        raise _error("idea_not_found", str(exc), 404) from exc


@router.get("/metrics")
async def metrics() -> dict[str, int]:
    return {"registered_users": service.repository.account_count(), "active_runs": len(service.repository.runs)}


@router.get("/ops/dashboard")
async def ops_dashboard(_user_id: str = Depends(current_user)) -> dict[str, object]:
    """Expose M13's operational dashboard through the public gateway."""
    url = os.getenv("M13_URL", "http://m13-agenticops:8013").rstrip("/") + "/dashboard"
    try:
        async with httpx.AsyncClient(timeout=5) as client:
            response = await client.get(url)
            response.raise_for_status()
            payload = response.json()
            if not isinstance(payload, dict):
                raise ValueError("M13 returned a non-object dashboard")
            return payload
    except (httpx.HTTPError, ValueError) as exc:
        raise _error("agenticops_unavailable", "The operational dashboard is unavailable.", 502) from exc
