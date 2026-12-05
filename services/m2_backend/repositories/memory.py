"""Deterministic repository used by the gateway adapter and unit tests.

The SQLAlchemy models remain the production persistence contract; this adapter
keeps API tests independent from a running PostgreSQL instance.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from uuid import uuid4

from services.shared.schemas import ProfileUpdate, RunResponse, StudentProfile


@dataclass
class Account:
    user_id: str
    email: str
    password_hash: str
    profile: StudentProfile


@dataclass
class MemoryRepository:
    accounts: dict[str, Account] = field(default_factory=dict)
    runs: dict[str, RunResponse] = field(default_factory=dict)
    run_owners: dict[str, str] = field(default_factory=dict)
    events: dict[str, list[dict[str, object]]] = field(default_factory=dict)

    def account_by_email(self, email: str) -> Account | None:
        return next((account for account in self.accounts.values() if account.email == email), None)

    def save_account(self, email: str, password_hash: str) -> Account:
        user_id = str(uuid4())
        account = Account(user_id, email, password_hash, StudentProfile(user_id=user_id, profile_version=1, hours_per_week=0, weeks_available=0, team_size=1))
        self.accounts[user_id] = account
        return account

    def profile(self, user_id: str) -> StudentProfile:
        return self.accounts[user_id].profile

    def update_profile(self, user_id: str, update: ProfileUpdate) -> StudentProfile:
        current = self.profile(user_id)
        profile = StudentProfile(user_id=user_id, profile_version=current.profile_version + 1, **update.model_dump())
        self.accounts[user_id].profile = profile
        return profile

    def save_run(self, run: RunResponse, user_id: str) -> RunResponse:
        self.runs[run.run_id] = run
        self.run_owners[run.run_id] = user_id
        self.events[run.run_id] = [{"event": "queued", "run_id": run.run_id, "step_id": 0, "agent": "gateway", "status": run.status, "cost_usd": 0.0, "message": "Run queued"}]
        return run

    def run_owner(self, run_id: str) -> str | None:
        return self.run_owners.get(run_id)

    def event(self, run_id: str, event: dict[str, object]) -> None:
        self.events.setdefault(run_id, []).append(event)
