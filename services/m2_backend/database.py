"""Database configuration and SQLAlchemy model registry for M2."""

from __future__ import annotations

import os
from collections.abc import Iterator
from contextlib import contextmanager

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from .models import Base


def database_url() -> str:
    """Return the configured database URL without embedding credentials."""

    return os.getenv("DATABASE_URL", "postgresql+psycopg://postgres:postgres@localhost:5432/idea_validator")


def create_session_factory(url: str | None = None) -> sessionmaker[Session]:
    """Create a session factory; callers may pass SQLite for isolated tests."""

    engine = create_engine(url or database_url(), pool_pre_ping=True)
    return sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)


def create_schema(url: str | None = None) -> None:
    """Create tables for local smoke tests; production uses Alembic migrations."""

    factory = create_session_factory(url)
    Base.metadata.create_all(factory.kw["bind"])


@contextmanager
def session_scope(factory: sessionmaker[Session]) -> Iterator[Session]:
    """Commit a unit of work or roll it back when an exception occurs."""

    session = factory()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()
