"""M2 business layer; routes never access repositories directly."""

from __future__ import annotations

import asyncio
import base64
import hashlib
import hmac
import json
import logging
import os
from typing import Literal
from uuid import UUID, uuid4

import httpx

from services.agentic.guardrails import verify_claim
from services.m2_backend.repositories.memory import MemoryRepository
from services.m2_backend.repositories.sql import SqlRepository, VersionConflict
from services.shared.schemas import (
    AuthResponse,
    ChallengeEvaluation,
    ChallengeRequest,
    IdeaRevision,
    ProfileUpdate,
    RunResponse,
    StudentProfile,
    VerdictInput,
    VerdictOutput,
    WhatIfRequest,
    WorkflowRequest,
    WorkflowResult,
)


def _password(password: str, salt: bytes | None = None) -> str:
    salt = salt or os.urandom(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 120_000)
    return base64.urlsafe_b64encode(salt + digest).decode()


def _verify(password: str, stored: str) -> bool:
    raw = base64.urlsafe_b64decode(stored.encode())
    return hmac.compare_digest(_password(password, raw[:16]), stored)


def token_secret(secret: str | None = None) -> str:
    secret_value = secret if secret is not None else os.getenv("API_TOKEN_SECRET", "")
    if os.getenv("APP_ENV", "").strip().lower() == "production":
        if (len(secret_value.strip()) < 32 or secret_value.strip().lower() in {
            "local-development-only", "change-me", "changeme", "secret", "password",
        }):
            raise RuntimeError("API_TOKEN_SECRET must be a non-default secret of at least 32 characters in production")
    elif not secret_value:
        secret_value = "local-development-only"
    return secret_value


class BackendService:
    def __init__(self, repository: SqlRepository | None = None, secret: str | None = None) -> None:
        secret_value = token_secret(secret)
        database_url = os.getenv("DATABASE_URL")
        self.repository = repository or (SqlRepository(database_url) if database_url else MemoryRepository())
        self.secret = secret_value.encode()
        # Canonical requests of runs paused for approval or input, keyed by run ID.
        self.paused_requests: dict[str, WorkflowRequest] = {}

    def _token(self, user_id: str) -> str:
        signature = hmac.new(self.secret, user_id.encode(), hashlib.sha256).hexdigest()
        return f"{user_id}.{signature}"

    def authenticate(self, token: str) -> str:
        user_id, _, signature = token.partition(".")
        expected = hmac.new(self.secret, user_id.encode(), hashlib.sha256).hexdigest()
        if not user_id or not hmac.compare_digest(signature, expected) or not self.repository.has_account(user_id):
            raise ValueError("invalid authentication token")
        return user_id

    def register(self, email: str, password: str) -> AuthResponse:
        account = self.repository.save_account(email, _password(password))
        return AuthResponse(user_id=str(account.id), token=self._token(str(account.id)))

    def login(self, email: str, password: str) -> AuthResponse:
        account = self.repository.account_by_email(email)
        if not account or not _verify(password, account.password_hash):
            raise ValueError("invalid email or password")
        return AuthResponse(user_id=str(account.id), token=self._token(str(account.id)))

    def profile(self, user_id: str) -> StudentProfile:
        return self.repository.profile(user_id)

    def update_profile(self, user_id: str, update: ProfileUpdate) -> StudentProfile:
        return self.repository.update_profile(user_id, update)

    def start_run(self, user_id: str, workflow_type: Literal["discover", "validate"], request: WorkflowRequest) -> RunResponse:
        run = RunResponse(run_id=str(uuid4()), workflow_type=workflow_type, status="queued", profile_version=self.profile(user_id).profile_version)
        return self.repository.save_run(run, user_id)

    def resume_request(self, run_id: str, *, approve: str | None = None,
                       answer: str | None = None) -> WorkflowRequest:
        """Return the paused request updated with the user's approval or answer."""
        request = self.paused_requests.pop(run_id, None)
        if request is None:
            raise LookupError("The paused workflow context is no longer available; start a new run.")
        updates: dict[str, object] = {}
        if approve:
            updates["approved_operations"] = sorted({*request.approved_operations, approve})
        if answer is not None:
            updates["clarifications"] = [*request.clarifications, answer][:5]
        return request.model_copy(update=updates)

    def _last_step(self, run_id: str) -> int:
        steps = [event.get("step_id", 0) for event in self.repository.events.get(run_id, [])]
        return max((step for step in steps if isinstance(step, int) and step < 999), default=0)

    async def execute_run(self, run_id: str, request: WorkflowRequest) -> None:
        run = self.repository.runs[run_id]
        run.status = "running"
        run.pending = None
        try:
            async with asyncio.timeout(160):
                stream_timeout = min(140, max(30, float(os.getenv("WORKFLOW_STREAM_READ_TIMEOUT_SECONDS", "30"))))
                async with httpx.AsyncClient(timeout=httpx.Timeout(30, read=stream_timeout)) as client:
                    url = os.getenv("M3_URL", "http://m3-orchestrator:8002").rstrip("/") + "/execute"
                    body = {"run_id": run_id, "kind": run.workflow_type, "request": request.model_dump(mode="json"),
                            "step_offset": self._last_step(run_id)}
                    async with client.stream("POST", url, json=body) as response:
                        response.raise_for_status()
                        async for line in response.aiter_lines():
                            if not line:
                                continue
                            event = json.loads(line)
                            if event.get("run_id") != run_id:
                                raise ValueError("mismatched orchestration run")
                            if event.get("event") == "completed":
                                result = WorkflowResult.model_validate(event["result"])
                                self.repository.save_results(run, result, request.profile)
                                run.result = result
                                run.status = "completed"
                            elif event.get("event") == "failed":
                                run.status = "failed"
                                run.error = event["message"]
                            elif event.get("event") in ("awaiting_approval", "awaiting_input"):
                                self.paused_requests[run_id] = request
                                run.pending = {key: event[key] for key in ("operation", "forecast", "questions")
                                               if key in event}
                                run.pending["kind"] = "approval" if event["event"] == "awaiting_approval" else "input"
                                run.status = event["event"]
                            self.repository.event(run_id, event)
                            if run.status in ("completed", "failed", "awaiting_approval", "awaiting_input"):
                                break
                        if run.status not in ("completed", "failed", "awaiting_approval", "awaiting_input"):
                            raise ValueError("orchestrator stream ended without a result")
        except Exception:
            logging.getLogger(__name__).exception("Workflow failed: %s", run_id)
            run.status = "failed"
            run.error = "Workflow could not complete. Check the internal services and retry."
            self.repository.event(run_id, {"event": "failed", "run_id": run_id, "step_id": 999,
                                          "agent": "gateway", "status": "failed", "cost_usd": 0.0, "message": run.error})

    async def revise(self, user_id: str, idea_id: UUID, change: ChallengeRequest | WhatIfRequest) -> IdeaRevision:
        history = self.repository.history(user_id, idea_id)
        latest = history.versions[-1] if history.versions else None
        if not latest or latest.version != change.base_version:
            raise VersionConflict("The idea has changed. Reload its history.")
        base = latest.verdict
        if base is None or history.profile is None:
            raise VersionConflict("The original workflow context is unavailable for this version.")
        payload = VerdictInput(idea_id=str(idea_id), version=latest.version + 1, run_id=base.run_id,
                               profile=history.profile, profile_version=base.profile_version,
                               rubric_version=base.rubric_version, scores=base.scores)
        kind: Literal["challenge", "whatif"]
        if isinstance(change, ChallengeRequest):
            kind = "challenge"
            quotes = {e.evidence_id: e.quote for e in history.evidence}
            claim = change.claim.strip()
            check = verify_claim(claim, change.evidence_ids, quotes.get)
            if not claim or not check.supported:
                raise ValueError(check.reason or "Enter a claim to challenge.")
            # An existing citation alone does not substantiate an objection.
            # Until a semantic critic is available, accept only an exact excerpt.
            if not any(claim.casefold() in quotes[eid].casefold() for eid in change.evidence_ids):
                raise ValueError("The objection must quote its supporting evidence exactly.")
            previous = [r.change for r in history.versions if isinstance(r.change, ChallengeRequest)
                        and r.change.dimension == change.dimension]
            if any(c.claim.strip().casefold() == claim.casefold() and set(c.evidence_ids) == set(change.evidence_ids)
                   for c in previous):
                raise VersionConflict("This objection has already been applied.")
            body = ChallengeEvaluation(payload=payload, objection=change, previous_count=len(previous)).model_dump(mode="json")
        else:
            kind = "whatif"
            score = next(s for s in payload.scores if s.dimension == change.dimension)
            if score.score == change.new_score:
                raise ValueError("Choose a score different from the current score.")
            score.score = change.new_score
            body = payload.model_dump(mode="json")
        url = os.getenv("M11_URL", "http://m11-verdict:8011").rstrip("/")
        async with httpx.AsyncClient(timeout=30) as client:
            response = await client.post(f"{url}/{kind}", json=body)
            response.raise_for_status()
        try:
            verdict = VerdictOutput.model_validate(response.json())
            if ((verdict.idea_id, verdict.version, verdict.run_id, verdict.rubric_version, verdict.profile_version)
                    != (payload.idea_id, payload.version, payload.run_id, payload.rubric_version, payload.profile_version)
                    or {s.dimension for s in verdict.scores} != {s.dimension for s in payload.scores}):
                raise ValueError("Mismatched revision")
        except ValueError as exc:
            raise httpx.DecodingError("Invalid verdict response") from exc
        revision = IdeaRevision(version=verdict.version, kind=kind, label=verdict.verdict.value, verdict=verdict, change=change)
        self.repository.append_revision(idea_id, revision)
        return revision
