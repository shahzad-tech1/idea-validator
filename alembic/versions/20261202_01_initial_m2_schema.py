"""Create the initial M2 persistence schema."""

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision = "20261202_01"
down_revision = None
branch_labels = None
depends_on = None

uuid = postgresql.UUID(as_uuid=True)
json_data = sa.JSON()


def upgrade() -> None:
    op.create_table("users", sa.Column("id", uuid, primary_key=True), sa.Column("email", sa.String(320), nullable=False), sa.Column("password_hash", sa.String(255), nullable=False), sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False), sa.UniqueConstraint("email", name="uq_users_email"))
    op.create_index("ix_users_email", "users", ["email"])
    op.create_table("student_profiles", sa.Column("id", uuid, primary_key=True), sa.Column("user_id", uuid, sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False), sa.Column("skills", json_data, nullable=False), sa.Column("hours_per_week", sa.Integer, nullable=False), sa.Column("weeks_available", sa.Integer, nullable=False), sa.Column("team_size", sa.Integer, nullable=False), sa.Column("compute", sa.String(64), nullable=False), sa.Column("goal", sa.String(32), nullable=False), sa.Column("profile_version", sa.Integer, nullable=False, server_default="1"), sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False), sa.UniqueConstraint("user_id", name="uq_student_profiles_user_id"))
    op.create_table("niches", sa.Column("id", uuid, primary_key=True), sa.Column("name", sa.String(160), nullable=False), sa.Column("description", sa.Text), sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False), sa.UniqueConstraint("name", name="uq_niches_name"))
    op.create_table("ideas", sa.Column("id", uuid, primary_key=True), sa.Column("user_id", uuid, sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False), sa.Column("niche_id", uuid, sa.ForeignKey("niches.id", ondelete="SET NULL")), sa.Column("title", sa.String(255), nullable=False), sa.Column("description", sa.Text, nullable=False), sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False))
    op.create_table("idea_versions", sa.Column("id", uuid, primary_key=True), sa.Column("idea_id", uuid, sa.ForeignKey("ideas.id", ondelete="CASCADE"), nullable=False), sa.Column("version", sa.Integer, nullable=False), sa.Column("profile_version", sa.Integer, nullable=False), sa.Column("rubric_version", sa.String(64), nullable=False), sa.Column("scores", json_data, nullable=False), sa.Column("evidence_ids", json_data, nullable=False), sa.Column("gate_outcomes", json_data, nullable=False), sa.Column("verdict", sa.String(32)), sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False), sa.UniqueConstraint("idea_id", "version", name="uq_idea_versions_idea_version"))
    op.create_table("workflow_runs", sa.Column("id", uuid, primary_key=True), sa.Column("user_id", uuid, sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False), sa.Column("run_id", sa.String(64), nullable=False), sa.Column("workflow_type", sa.String(16), nullable=False), sa.Column("status", sa.String(32), nullable=False), sa.Column("budget_state", sa.String(32), nullable=False), sa.Column("cost_usd", sa.Float, nullable=False, server_default="0"), sa.Column("trace_summary", json_data, nullable=False), sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False), sa.UniqueConstraint("run_id", name="uq_workflow_runs_run_id"))
    op.create_index("ix_workflow_runs_run_id", "workflow_runs", ["run_id"])
    op.create_table("idea_cards", sa.Column("id", uuid, primary_key=True), sa.Column("niche_id", uuid, sa.ForeignKey("niches.id", ondelete="SET NULL")), sa.Column("source_url", sa.Text, nullable=False), sa.Column("source_hash", sa.String(128), nullable=False), sa.Column("source_platform", sa.String(64), nullable=False), sa.Column("published_at", sa.Date), sa.Column("retrieved_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False), sa.Column("vector_ref", sa.String(255)), sa.UniqueConstraint("source_url", name="uq_idea_cards_source_url"), sa.UniqueConstraint("source_hash", name="uq_idea_cards_source_hash"))
    op.create_index("ix_idea_cards_source_hash", "idea_cards", ["source_hash"])


def downgrade() -> None:
    op.drop_index("ix_idea_cards_source_hash", table_name="idea_cards")
    op.drop_table("idea_cards")
    op.drop_index("ix_workflow_runs_run_id", table_name="workflow_runs")
    op.drop_table("workflow_runs")
    op.drop_table("idea_versions")
    op.drop_table("ideas")
    op.drop_table("niches")
    op.drop_table("student_profiles")
    op.drop_index("ix_users_email", table_name="users")
    op.drop_table("users")
