"""add movie description and images

Revision ID: 1d1f59f53764
Revises: bbb442fc3ac8
Create Date: 2026-01-04 21:20:14.916940

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.orm import Session
import re


# revision identifiers, used by Alembic.
revision: str = '1d1f59f53764'
down_revision: Union[str, Sequence[str], None] = 'bbb442fc3ac8'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

MOVIE_IMAGES = {
    "5ccce38c-93b6-4037-b06f-afaac6d6ed76": "/d5iIlFn5s0ImszYzBPb8JPIfbXD.jpg",
    "cf3b1769-b4b0-486d-b66b-7bf42ac835aa": "/pB8BM7pdSp6B6Ih7QZ4DrQ3PmJK.jpg",
    "2ef25d48-df26-45b5-938c-49a5855969d8": "/6yoghtyTpznpBik8EngEmJskVUO.jpg",
    "25cb72bb-bf8c-46f1-a2d0-0d6c86edfcf0": "/5BHuvQ6p9kfc091Z8RiFNhCwL4b.jpg",
    "3948f5be-1dd1-497c-a0ab-ddc606ee8eb1": "/3bhkrj58Vtu7enYsRolD1fZdja1.jpg",
    "fe409980-b223-4c57-90c3-b0da42f01f4c": "/hek3koDUyRQk7FIhPXsa6mT2Zc3.jpg",
    "bfa1b07a-329d-489e-8dcb-f00901d42b38": "/d5NXSklXo0qyIYkgV94XAgMIckC.jpg",
    "52c47151-c9fd-4235-a608-e7174e91634f": "/x2FJsf1ElAgr63Y3PNPtJrcmpoe.jpg",
    "a57e77ae-652e-4daf-9591-e5dd1ec7d4b5": "/9xjZS2rlVxm8SFx8kPC3aIGCOYQ.jpg",
    "031f1a3a-b026-42d5-8aef-4a6434715a78": "/kyeqWdyUXW608qlYkRqosgbbJyK.jpg",
    "f7cd1e9a-f989-4f21-ae4d-2da2d6542cd9": "/ty8TGRuvJLPUmAR1H1nRIsgwvim.jpg",
    "49daaac1-fb5f-4430-bdc9-daf8746b9002": "/6oom5QYQ2yQTMJIbnvbkBL9cHo6.jpg",
    "694d56dd-67d5-4b2f-aee9-651531ef10f6": "/5VTN0pR8gcqV3EPUHHfMGnJYN9L.jpg",
    "a4c24df8-30bf-4cd9-8a27-62e9ae5937f7": "/rCzpDGLbOoPwLjy3OAm5NUPOTrC.jpg",
    "7ee6ef5a-1de9-4d3f-96ea-912975d0bdb5": "/oYuLEt3zVCKq57qu2F8dT7NIa6f.jpg",
    "fcae6b03-8d01-467a-a380-78450e5c263c": "/gEU2QniE6E77NI6lCU6MxlNBvIx.jpg",
    "741af84d-92ca-4c36-ba65-d3274059a308": "/qJ2tW6WMUDux911r6m7haRef0WH.jpg",
}


def clean_tmdb_path(path: str) -> str:
    """
    Fix cases like '/x.jpg/x.jpg'
    """
    match = re.search(r"(/[^/]+\\.jpg)", path)
    return match.group(1) if match else path


def upgrade():
    bind = op.get_bind()
    session = Session(bind=bind)

    for movie_id, raw_path in MOVIE_IMAGES.items():
        clean_path = clean_tmdb_path(raw_path)

        session.execute(
            sa.text("""
                UPDATE movies
                SET poster_url = :path,
                    backdrop_url = :path
                WHERE id = :id
            """),
            {
                "id": movie_id,
                "path": clean_path,
            },
        )

    session.commit()


def downgrade():
    bind = op.get_bind()
    session = Session(bind=bind)

    for movie_id in MOVIE_IMAGES.keys():
        session.execute(
            sa.text("""
                UPDATE movies
                SET poster_url = NULL,
                    backdrop_url = NULL
                WHERE id = :id
            """),
            {"id": movie_id},
        )

    session.commit()