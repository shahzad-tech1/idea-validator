from __future__ import annotations

import os
import subprocess
import sys


def test_initial_migration_up_and_down_on_fresh_sqlite(tmp_path) -> None:
    database = tmp_path / "migration-smoke.sqlite"
    environment = os.environ.copy()
    environment["DATABASE_URL"] = f"sqlite:///{database.as_posix()}"
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

    upgrade = subprocess.run(
        [sys.executable, "-m", "alembic", "upgrade", "head"],
        check=False,
        cwd=root,
        env=environment,
        capture_output=True,
        text=True,
    )
    assert upgrade.returncode == 0, upgrade.stderr
    downgrade = subprocess.run(
        [sys.executable, "-m", "alembic", "downgrade", "base"],
        check=False,
        cwd=root,
        env=environment,
        capture_output=True,
        text=True,
    )
    assert downgrade.returncode == 0, downgrade.stderr
