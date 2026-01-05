"""add movie description and images

Revision ID: bbb442fc3ac8
Revises: 91f269524e75
Create Date: 2026-01-04 21:15:18.703578

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'bbb442fc3ac8'
down_revision: Union[str, Sequence[str], None] = '91f269524e75'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.add_column(
        "movies",
        sa.Column("description", sa.Text(), nullable=True),
    )
    op.add_column(
        "movies",
        sa.Column("poster_url", sa.String(500), nullable=True),
    )
    op.add_column(
        "movies",
        sa.Column("backdrop_url", sa.String(500), nullable=True),
    )


def downgrade():
    op.drop_column("movies", "backdrop_url")
    op.drop_column("movies", "poster_url")
    op.drop_column("movies", "description")