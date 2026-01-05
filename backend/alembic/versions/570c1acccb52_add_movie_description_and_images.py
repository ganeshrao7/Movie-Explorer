"""add movie description and images

Revision ID: 570c1acccb52
Revises: 1d1f59f53764
Create Date: 2026-01-05 20:49:27.214645

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '570c1acccb52'
down_revision: Union[str, Sequence[str], None] = '1d1f59f53764'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
