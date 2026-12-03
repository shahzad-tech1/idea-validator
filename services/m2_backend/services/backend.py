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
from uuid import uuid4

import httpx

from services.m2_backend.repositories.memory import MemoryRepository
from services.shared.schemas import (
    AuthResponse,
    ProfileUpdate,
    RunResponse,
    StudentProfile,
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


class BackendService:
    def __init__(self, repository: MemoryRepository | None = None, secret: str | None = None) -> None:
        self.repository = repository or MemoryRepository()
        secret_value = secret or os.getenv("API_TOKEN_SECRET") or "local-development-only"
        self.secret = secret_value.encode()

    def _token(self, user_id: str) -> str:
        signature = hmac.new(self.secret, user_id.encode(), hashlib.sha256).hexdigest()
        return f"{user_id}.{signature}"

    def authenticate(self, token: str) -> str:
        user_id, _, signature = token.partition(".")
        expected = hmac.new(self.secret, user_id.encode(), hashlib.sha256).hexdigest()
        if not user_id or not hmac.compare_digest(signature, expected) or user_id not in self.repository.accounts:
            raise ValueError("invalid authentication token")
        return user_id

    def register(self, email: str, password: str) -> AuthResponse:
        if self.repository.account_by_email(email):
            raise ValueError("email is already registered")
        account = self.repository.save_account(email, _password(password))
        return AuthResponse(user_id=account.user_id, token=self._token(account.user_id))

    def login(self, email: str, password: str) -> AuthResponse:
        account = self.repository.account_by_email(email)
        if not account or not _verify(password, account.password_hash):
            raise ValueError("invalid email or password")
        return AuthResponse(user_id=account.user_id, token=self._token(account.user_id))

    def profile(self, user_id: str) -> StudentProfile:
        return self.repository.profile(user_id)

    def update_profile(self, user_id: str, update: ProfileUpdate) -> StudentProfile:
        return self.repository.update_profile(user_id, update)

    def start_run(self, user_id: str, workflow_type: Literal["discover", "validate"], request: WorkflowRequest) -> RunResponse:
        run = RunResponse(run_id=str(uuid4()), workflow_type=workflow_type, status="queued", profile_version=self.profile(user_id).profile_version)
        return self.repository.save_run(run, user_id)

    async def execute_run(self, run_id: str, request: WorkflowRequest) -> None:
        run = self.repository.runs[run_id]
        run.status = "running"
        try:
            async with asyncio.timeout(160):
                async with httpx.AsyncClient(timeout=30) as client:
                    url = os.getenv("M3_URL", "http://m3-orchestrator:8002").rstrip("/") + "/execute"
                    async with client.stream("POST", url, json={"run_id": run_id, "kind": run.workflow_type,
                                                              "request": request.model_dump(mode="json")}) as response:
                        response.raise_for_status()
                        async for line in response.aiter_lines():
                            if not line:
                                continue
                            event = json.loads(line)
                            if event.get("run_id") != run_id:
                                raise ValueError("mismatched orchestration run")
                            if event.get("event") == "completed":
                                run.result = WorkflowResult.model_validate(event["result"])
                                run.status = "completed"
                            elif event.get("event") == "failed":
                                run.status = "failed"
                                run.error = event["message"]
                            self.repository.event(run_id, event)
                        if run.status not in ("completed", "failed"):
                            raise ValueError("orchestrator stream ended without a result")
        except Exception:
            logging.getLogger(__name__).exception("Workflow failed: %s", run_id)
            run.status = "failed"
            run.error = "Workflow could not complete. Check the internal services and retry."
            self.repository.event(run_id, {"event": "failed", "run_id": run_id, "step_id": 999,
                                          "agent": "gateway", "status": "failed", "cost_usd": 0.0, "message": run.error})
