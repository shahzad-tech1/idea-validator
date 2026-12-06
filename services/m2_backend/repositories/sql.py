"""Durable accounts, profiles and idea history. Live run streams are process-local."""

from functools import cached_property
from uuid import UUID

from sqlalchemy import create_engine, func, select, update
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from services.m2_backend import models as db
from services.m2_backend.database import session_scope
from services.shared.schemas import (
    IdeaHistory,
    IdeaRevision,
    IdeaSummary,
    ProfileUpdate,
    RunResponse,
    StudentProfile,
    WorkflowResult,
)


class VersionConflict(ValueError):
    pass


class SqlRepository:
    def __init__(self, url: str) -> None:
        self.url = url
        self.runs: dict[str, RunResponse] = {}
        self.run_owners: dict[str, str] = {}
        self.events: dict[str, list[dict[str, object]]] = {}

    @cached_property
    def sessions(self) -> sessionmaker[Session]:
        if self.url == "sqlite://":
            engine = create_engine(self.url, poolclass=StaticPool, connect_args={"check_same_thread": False})
        else:
            engine = create_engine(self.url, pool_pre_ping=True)
        if engine.dialect.name == "sqlite":
            db.Base.metadata.create_all(engine)
        return sessionmaker(engine, expire_on_commit=False)

    def save_account(self, email: str, password_hash: str) -> db.User:
        user = db.User(email=email, password_hash=password_hash)
        user.profile = db.StudentProfile(hours_per_week=0, weeks_available=0, team_size=1,
                                         compute="", goal="portfolio", profile_version=1)
        try:
            with session_scope(self.sessions) as session:
                session.add(user)
        except IntegrityError:
            if self.account_by_email(email):
                raise ValueError("email is already registered") from None
            raise
        return user

    def account_by_email(self, email: str) -> db.User | None:
        with self.sessions() as session:
            return session.scalar(select(db.User).where(db.User.email == email))

    def has_account(self, user_id: str) -> bool:
        with self.sessions() as session:
            return session.get(db.User, UUID(user_id)) is not None

    def account_count(self) -> int:
        with self.sessions() as session:
            return session.query(db.User).count()

    def profile(self, user_id: str) -> StudentProfile:
        with self.sessions() as session:
            row = session.scalars(select(db.StudentProfile).where(db.StudentProfile.user_id == UUID(user_id))).one()
            return StudentProfile.model_validate(row, from_attributes=True)

    def update_profile(self, user_id: str, change: ProfileUpdate) -> StudentProfile:
        with session_scope(self.sessions) as session:
            row = session.scalars(update(db.StudentProfile).where(db.StudentProfile.user_id == UUID(user_id))
                                  .values(**change.model_dump(mode="json"), profile_version=db.StudentProfile.profile_version + 1)
                                  .returning(db.StudentProfile)).one()
            return StudentProfile.model_validate(row, from_attributes=True)

    def save_run(self, run: RunResponse, user_id: str) -> RunResponse:
        self.runs[run.run_id] = run
        self.run_owners[run.run_id] = user_id
        self.event(run.run_id, {"event": "queued", "run_id": run.run_id, "step_id": 0,
                                "agent": "gateway", "status": run.status, "cost_usd": 0.0, "message": "Run queued"})
        return run

    def run_owner(self, run_id: str) -> str | None:
        return self.run_owners.get(run_id)

    def event(self, run_id: str, event: dict[str, object]) -> None:
        self.events.setdefault(run_id, []).append(event)

    @staticmethod
    def _version_row(idea_id: UUID, revision: IdeaRevision) -> db.IdeaVersion:
        verdict = revision.verdict
        assert verdict is not None
        return db.IdeaVersion(
            idea_id=idea_id, version=revision.version, profile_version=verdict.profile_version,
            rubric_version=verdict.rubric_version, verdict=verdict.verdict.value,
            scores={s.dimension: s.score for s in verdict.scores},
            evidence_ids=sorted({eid for s in verdict.scores for eid in s.evidence_ids}),
            gate_outcomes=verdict.gates, snapshot=revision.model_dump(mode="json"),
        )

    def save_results(self, run: RunResponse, result: WorkflowResult, profile: StudentProfile) -> None:
        owner = UUID(self.run_owners[run.run_id])
        context = {"profile": profile.model_dump(mode="json"), **result.model_dump(mode="json", exclude={"ideas", "niches", "debate"})}
        with session_scope(self.sessions) as session:
            for item in result.ideas:
                verdict = item.verdict
                if (verdict.version != 1 or verdict.run_id != run.run_id
                        or verdict.profile_version != profile.profile_version or str(owner) != str(profile.user_id)):
                    raise ValueError("Initial verdict does not match its run")
                idea_id = UUID(verdict.idea_id)
                idea = db.Idea(id=idea_id, user_id=owner, title=item.title[:255], description=item.summary, context=context)
                idea.versions.append(self._version_row(idea_id, IdeaRevision(
                    version=1, kind=run.workflow_type, label=verdict.verdict.value, verdict=verdict)))
                session.add(idea)

    def ideas(self, user_id: str) -> list[IdeaSummary]:
        latest = (select(func.max(db.IdeaVersion.version)).where(db.IdeaVersion.idea_id == db.Idea.id)
                  .correlate(db.Idea).scalar_subquery())
        query = (select(db.Idea.id, db.Idea.title, db.Idea.description, db.IdeaVersion.version, db.IdeaVersion.verdict)
                 .join(db.IdeaVersion).where(db.Idea.user_id == UUID(user_id), db.IdeaVersion.version == latest)
                 .order_by(db.Idea.created_at.desc(), db.Idea.id))
        with self.sessions() as session:
            return [IdeaSummary(idea_id=str(key), title=title, summary=description, version=version, label=label)
                    for key, title, description, version, label in session.execute(query)]

    def history(self, user_id: str, idea_id: UUID) -> IdeaHistory:
        with self.sessions() as session:
            idea = session.scalar(select(db.Idea).where(db.Idea.id == idea_id, db.Idea.user_id == UUID(user_id)))
            if idea is None:
                raise LookupError("Idea not found")
            versions = [IdeaRevision.model_validate(row.snapshot) if row.snapshot else IdeaRevision(
                version=row.version, kind="legacy", label=row.verdict, verdict=None)
                for row in sorted(idea.versions, key=lambda row: row.version)]
            context = idea.context or {"profile": None, "evidence": [], "limitations": []}
            return IdeaHistory(idea_id=str(idea_id), versions=versions, **context)

    def compare(self, user_id: str, ids: list[UUID]) -> dict:
        from services.shared.schemas import DIMENSION_NAMES

        latest = (select(func.max(db.IdeaVersion.version)).where(db.IdeaVersion.idea_id == db.Idea.id)
                  .correlate(db.Idea).scalar_subquery())
        query = (select(db.Idea.id, db.Idea.title, db.IdeaVersion.version, db.IdeaVersion.scores)
                 .join(db.IdeaVersion).where(db.Idea.user_id == UUID(user_id), db.Idea.id.in_(ids),
                                             db.IdeaVersion.version == latest))
        with self.sessions() as session:
            rows = {row.id: row for row in session.execute(query)}
        if len(rows) != len(ids):
            raise LookupError("Idea not found")
        return {"idea_ids": [str(key) for key in ids],
                "ideas": [{"id": str(key), "title": rows[key].title, "version": rows[key].version,
                           "scores": rows[key].scores} for key in ids],
                "dimensions": list(DIMENSION_NAMES)}

    def append_revision(self, idea_id: UUID, revision: IdeaRevision) -> None:
        # The unique (idea_id, version) index arbitrates simultaneous appends.
        try:
            with session_scope(self.sessions) as session:
                session.add(self._version_row(idea_id, revision))
        except IntegrityError as exc:
            raise VersionConflict("The idea has changed. Reload its history.") from exc
