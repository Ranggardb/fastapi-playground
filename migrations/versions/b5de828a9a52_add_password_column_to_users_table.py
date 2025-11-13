"""add password column to users table

Revision ID: b5de828a9a52
Revises: dafaeacefa6f
Create Date: 2025-11-10 16:10:43.262353

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'b5de828a9a52'
down_revision: Union[str, Sequence[str], None] = 'dafaeacefa6f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('users', sa.Column('password', sa.String(length=100), nullable=False))


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('users', 'password')
