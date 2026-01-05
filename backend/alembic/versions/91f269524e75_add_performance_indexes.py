"""add performance indexes

Revision ID: 91f269524e75
Revises: 47fd79193700
Create Date: 2026-01-03 10:12:52.930673

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '91f269524e75'
down_revision: Union[str, Sequence[str], None] = '47fd79193700'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
