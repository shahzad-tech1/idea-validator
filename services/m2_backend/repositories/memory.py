"""Isolated SQLite repository for ephemeral applications and tests."""

from .sql import SqlRepository


class MemoryRepository(SqlRepository):
    def __init__(self) -> None:
        super().__init__("sqlite://")
