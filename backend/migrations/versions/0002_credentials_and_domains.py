"""add password hashes and institution email domains

Revision ID: 0002_credentials_and_domains
Revises: 0001_identity_foundation
"""

from alembic import op
import sqlalchemy as sa

revision = "0002_credentials_and_domains"
down_revision = "0001_identity_foundation"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column("universities", sa.Column("email_domain", sa.String(160), nullable=True))
    op.add_column("users", sa.Column("password_hash", sa.String(255), nullable=True))


def downgrade() -> None:
    op.drop_column("users", "password_hash")
    op.drop_column("universities", "email_domain")
