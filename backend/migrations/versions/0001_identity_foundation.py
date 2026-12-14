"""create tenant and identity foundation tables

Revision ID: 0001_identity_foundation
Revises:
"""

from alembic import op
import sqlalchemy as sa

revision = "0001_identity_foundation"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table("universities", sa.Column("id", sa.String(36), primary_key=True), sa.Column("name", sa.String(160), nullable=False), sa.Column("slug", sa.String(80), nullable=False), sa.Column("created_at", sa.DateTime(timezone=True), nullable=False), sa.UniqueConstraint("slug"))
    op.create_index("ix_universities_slug", "universities", ["slug"], unique=False)
    op.create_table("campuses", sa.Column("id", sa.String(36), primary_key=True), sa.Column("university_id", sa.String(36), sa.ForeignKey("universities.id", ondelete="CASCADE"), nullable=False), sa.Column("name", sa.String(160), nullable=False), sa.Column("slug", sa.String(80), nullable=False), sa.UniqueConstraint("university_id", "slug", name="uq_campus_university_slug"))
    op.create_index("ix_campuses_university_id", "campuses", ["university_id"], unique=False)
    op.create_table("users", sa.Column("id", sa.String(36), primary_key=True), sa.Column("university_id", sa.String(36), sa.ForeignKey("universities.id"), nullable=False), sa.Column("email", sa.String(320), nullable=False), sa.Column("status", sa.String(32), nullable=False), sa.Column("created_at", sa.DateTime(timezone=True), nullable=False), sa.UniqueConstraint("email"))
    op.create_index("ix_users_email", "users", ["email"], unique=False)
    op.create_index("ix_users_university_id", "users", ["university_id"], unique=False)
    op.create_index("ix_users_university_status", "users", ["university_id", "status"], unique=False)
    op.create_table("private_identities", sa.Column("id", sa.String(36), primary_key=True), sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False), sa.Column("legal_name", sa.String(200)), sa.Column("matriculation_reference", sa.String(120)), sa.Column("verified_email", sa.String(320)), sa.Column("created_at", sa.DateTime(timezone=True), nullable=False), sa.UniqueConstraint("user_id"))
    op.create_table("public_profiles", sa.Column("id", sa.String(36), primary_key=True), sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False), sa.Column("bio", sa.Text()), sa.Column("visibility_mode", sa.String(32), nullable=False), sa.Column("created_at", sa.DateTime(timezone=True), nullable=False), sa.UniqueConstraint("user_id"))
    op.create_table("aliases", sa.Column("id", sa.String(36), primary_key=True), sa.Column("profile_id", sa.String(36), sa.ForeignKey("public_profiles.id", ondelete="CASCADE"), nullable=False), sa.Column("handle", sa.String(40), nullable=False), sa.Column("is_active", sa.Boolean(), nullable=False), sa.Column("created_at", sa.DateTime(timezone=True), nullable=False), sa.UniqueConstraint("profile_id"), sa.UniqueConstraint("handle"))
    op.create_index("ix_aliases_handle", "aliases", ["handle"], unique=False)
    op.create_table("verification_records", sa.Column("id", sa.String(36), primary_key=True), sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False), sa.Column("method", sa.String(40), nullable=False), sa.Column("status", sa.String(32), nullable=False), sa.Column("reviewer_note", sa.Text()), sa.Column("created_at", sa.DateTime(timezone=True), nullable=False))
    op.create_index("ix_verification_records_user_id", "verification_records", ["user_id"], unique=False)
    op.create_index("ix_verification_user_status", "verification_records", ["user_id", "status"], unique=False)
    op.create_table("devices", sa.Column("id", sa.String(36), primary_key=True), sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False), sa.Column("name", sa.String(120), nullable=False), sa.Column("revoked_at", sa.DateTime(timezone=True)))
    op.create_index("ix_devices_user_id", "devices", ["user_id"], unique=False)
    op.create_table("sessions", sa.Column("id", sa.String(36), primary_key=True), sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False), sa.Column("device_id", sa.String(36), sa.ForeignKey("devices.id", ondelete="SET NULL")), sa.Column("token_hash", sa.String(128), nullable=False), sa.Column("expires_at", sa.DateTime(timezone=True), nullable=False), sa.Column("revoked_at", sa.DateTime(timezone=True)), sa.UniqueConstraint("token_hash"))
    op.create_index("ix_sessions_user_id", "sessions", ["user_id"], unique=False)
    op.create_table("audit_logs", sa.Column("id", sa.String(36), primary_key=True), sa.Column("university_id", sa.String(36), sa.ForeignKey("universities.id", ondelete="SET NULL")), sa.Column("actor_user_id", sa.String(36), sa.ForeignKey("users.id", ondelete="SET NULL")), sa.Column("action", sa.String(120), nullable=False), sa.Column("target_type", sa.String(80), nullable=False), sa.Column("target_id", sa.String(36)), sa.Column("created_at", sa.DateTime(timezone=True), nullable=False))
    op.create_index("ix_audit_logs_university_id", "audit_logs", ["university_id"], unique=False)
    op.create_index("ix_audit_logs_actor_user_id", "audit_logs", ["actor_user_id"], unique=False)


def downgrade() -> None:
    for table in ["audit_logs", "sessions", "devices", "verification_records", "aliases", "public_profiles", "private_identities", "users", "campuses", "universities"]:
        op.drop_table(table)
