"""add audit

Revision ID: 35eea347c8b5
Revises: 725eb8c4200f
Create Date: 2026-01-03 10:07:13.445752

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "35eea347c8b5"
down_revision: Union[str, Sequence[str], None] = "725eb8c4200f"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    tables = [ "actors", "directors", "genres", "movie_reviews"]

    for table in tables:
        op.add_column(
            table,
            sa.Column(
                "updated_at",
                sa.DateTime(),
                server_default=sa.text("now()"),
                onupdate=sa.text("now()"),
            ),
        )
        op.add_column(table, sa.Column("created_by", sa.String(100), nullable=True))


def downgrade():
    tables = ["actors", "directors", "genres", "movie_reviews"]

    for table in tables:
        op.drop_column(table, "created_by")
        op.drop_column(table, "updated_at")
        op.drop_column(table, "created_at")
