"""Preserve workflow context and complete immutable verdicts."""

import sqlalchemy as sa

from alembic import op

revision = "20261204_02"
down_revision = "20261202_01"
branch_labels = None
depends_on = None


def upgrade() -> None:
    with op.batch_alter_table("student_profiles") as table:
        table.alter_column("hours_per_week", existing_type=sa.Integer(), type_=sa.Float(), existing_nullable=False)
        table.add_column(sa.Column("interests", sa.JSON(), nullable=False, server_default="[]"))
    op.add_column("ideas", sa.Column("context", sa.JSON(), nullable=True))
    op.add_column("idea_versions", sa.Column("snapshot", sa.JSON(), nullable=True))


def downgrade() -> None:
    op.drop_column("idea_versions", "snapshot")
    op.drop_column("ideas", "context")
    with op.batch_alter_table("student_profiles") as table:
        table.drop_column("interests")
        table.alter_column("hours_per_week", existing_type=sa.Float(), type_=sa.Integer(), existing_nullable=False)
