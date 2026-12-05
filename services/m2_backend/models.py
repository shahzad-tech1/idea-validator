"""Relational persistence models shared by M2, M6, and M11."""

from __future__ import annotations

from datetime import date, datetime
from typing import Any
from uuid import UUID, uuid4

from sqlalchemy import (
    JSON,
    Date,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
    Text,
    UniqueConstraint,
    Uuid,
    func,
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    """Declarative base for the versioned M2 schema."""


JsonColumn = JSON


class User(Base):
    __tablename__ = "users"

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid4)
    email: Mapped[str] = mapped_column(String(320), unique=True, index=True)
    password_hash: Mapped[str] = mapped_column(String(255))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    profile: Mapped[StudentProfile | None] = relationship(back_populates="user", uselist=False)
    ideas: Mapped[list[Idea]] = relationship(back_populates="user")


class StudentProfile(Base):
    __tablename__ = "student_profiles"

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid4)
    user_id: Mapped[UUID] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), unique=True)
    skills: Mapped[list[str]] = mapped_column(JsonColumn, default=list)
    hours_per_week: Mapped[float] = mapped_column(Float)
    interests: Mapped[list[str]] = mapped_column(JsonColumn, default=list, server_default="[]")
    weeks_available: Mapped[int] = mapped_column(Integer)
    team_size: Mapped[int] = mapped_column(Integer)
    compute: Mapped[str] = mapped_column(String(64))
    goal: Mapped[str] = mapped_column(String(32))
    profile_version: Mapped[int] = mapped_column(Integer, default=1)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    user: Mapped[User] = relationship(back_populates="profile")


class Niche(Base):
    __tablename__ = "niches"

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid4)
    name: Mapped[str] = mapped_column(String(160), unique=True)
    description: Mapped[str | None] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    ideas: Mapped[list[Idea]] = relationship(back_populates="niche")
    cards: Mapped[list[IdeaCard]] = relationship(back_populates="niche")


class Idea(Base):
    __tablename__ = "ideas"

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid4)
    user_id: Mapped[UUID] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    niche_id: Mapped[UUID | None] = mapped_column(ForeignKey("niches.id", ondelete="SET NULL"))
    title: Mapped[str] = mapped_column(String(255))
    description: Mapped[str] = mapped_column(Text)
    context: Mapped[dict[str, Any] | None] = mapped_column(JsonColumn)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    user: Mapped[User] = relationship(back_populates="ideas")
    niche: Mapped[Niche | None] = relationship(back_populates="ideas")
    versions: Mapped[list[IdeaVersion]] = relationship(back_populates="idea", cascade="all, delete-orphan")


class IdeaVersion(Base):
    __tablename__ = "idea_versions"
    __table_args__ = (UniqueConstraint("idea_id", "version", name="uq_idea_versions_idea_version"),)

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid4)
    idea_id: Mapped[UUID] = mapped_column(ForeignKey("ideas.id", ondelete="CASCADE"))
    version: Mapped[int] = mapped_column(Integer)
    profile_version: Mapped[int] = mapped_column(Integer)
    rubric_version: Mapped[str] = mapped_column(String(64))
    scores: Mapped[dict[str, Any]] = mapped_column(JsonColumn, default=dict)
    evidence_ids: Mapped[list[str]] = mapped_column(JsonColumn, default=list)
    gate_outcomes: Mapped[dict[str, Any]] = mapped_column(JsonColumn, default=dict)
    verdict: Mapped[str | None] = mapped_column(String(32))
    snapshot: Mapped[dict[str, Any] | None] = mapped_column(JsonColumn)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    idea: Mapped[Idea] = relationship(back_populates="versions")


class WorkflowRun(Base):
    __tablename__ = "workflow_runs"

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid4)
    user_id: Mapped[UUID] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    run_id: Mapped[str] = mapped_column(String(64), unique=True, index=True)
    workflow_type: Mapped[str] = mapped_column(String(16))
    status: Mapped[str] = mapped_column(String(32))
    budget_state: Mapped[str] = mapped_column(String(32))
    cost_usd: Mapped[float] = mapped_column(Float, default=0.0)
    trace_summary: Mapped[dict[str, Any]] = mapped_column(JsonColumn, default=dict)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class IdeaCard(Base):
    __tablename__ = "idea_cards"

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid4)
    niche_id: Mapped[UUID | None] = mapped_column(ForeignKey("niches.id", ondelete="SET NULL"))
    source_url: Mapped[str] = mapped_column(Text, unique=True)
    source_hash: Mapped[str] = mapped_column(String(128), unique=True, index=True)
    source_platform: Mapped[str] = mapped_column(String(64))
    published_at: Mapped[date | None] = mapped_column(Date)
    retrieved_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    vector_ref: Mapped[str | None] = mapped_column(String(255))
    niche: Mapped[Niche | None] = relationship(back_populates="cards")
