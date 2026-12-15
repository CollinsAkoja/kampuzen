"""add message requests

Revision ID: 0004_message_requests
Revises: 0003_account_security
"""

from alembic import op
import sqlalchemy as sa

revision = "0004_message_requests"
down_revision = "0003_account_security"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "message_requests",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("sender_user_id", sa.String(36), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False),
        sa.Column("recipient_user_id", sa.String(36), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False),
        sa.Column("body", sa.String(500), nullable=False),
        sa.Column("status", sa.String(24), nullable=False, server_default="pending"),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("responded_at", sa.DateTime(timezone=True)),
    )
    op.create_index("ix_message_requests_recipient_status", "message_requests", ["recipient_user_id", "status"], unique=False)
    op.create_index("ix_message_requests_sender_status", "message_requests", ["sender_user_id", "status"], unique=False)


def downgrade() -> None:
    op.drop_index("ix_message_requests_sender_status", table_name="message_requests")
    op.drop_index("ix_message_requests_recipient_status", table_name="message_requests")
    op.drop_table("message_requests")
