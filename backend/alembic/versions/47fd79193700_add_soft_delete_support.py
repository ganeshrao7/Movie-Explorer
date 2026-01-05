"""add soft delete support

Revision ID: 47fd79193700
Revises: 35eea347c8b5
Create Date: 2026-01-03 10:12:12.924976

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '47fd79193700'
down_revision: Union[str, Sequence[str], None] = '35eea347c8b5'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade():
    # --------------------
    # MOVIES
    # --------------------
    op.create_index(
        "idx_movies_release_year",
        "movies",
        ["release_year"]
    )

    op.create_index(
        "idx_movies_director_id",
        "movies",
        ["director_id"]
    )

    op.create_index(
        "idx_movies_is_deleted",
        "movies",
        ["is_deleted"]
    )

    op.execute("""
        CREATE INDEX idx_movies_active_release_year
        ON movies (release_year)
        WHERE is_deleted = false
    """)

    # --------------------
    # MOVIE_GENRES
    # --------------------
    op.create_index(
        "idx_movie_genres_movie_id",
        "movie_genres",
        ["movie_id"]
    )

    op.create_index(
        "idx_movie_genres_genre_id",
        "movie_genres",
        ["genre_id"]
    )

    # --------------------
    # MOVIE_CAST
    # --------------------
    op.create_index(
        "idx_movie_cast_movie_id",
        "movie_cast",
        ["movie_id"]
    )

    op.create_index(
        "idx_movie_cast_actor_id",
        "movie_cast",
        ["actor_id"]
    )

    # --------------------
    # MOVIE_REVIEWS
    # --------------------
    op.create_index(
        "idx_movie_reviews_movie_id",
        "movie_reviews",
        ["movie_id"]
    )

    op.create_unique_constraint(
        "uq_movie_reviews_movie_reviewer",
        "movie_reviews",
        ["movie_id", "reviewer_name"]
    )

    # --------------------
    # MOVIE_RATINGS_SUMMARY
    # --------------------
    op.create_index(
        "idx_movie_ratings_summary_movie_id",
        "movie_ratings_summary",
        ["movie_id"]
    )

    # --------------------
    # ACTORS
    # --------------------
    op.create_index(
        "idx_actors_name",
        "actors",
        ["name"]
    )

    # --------------------
    # DIRECTORS
    # --------------------
    op.create_index(
        "idx_directors_name",
        "directors",
        ["name"]
    )

    # --------------------
    # GENRES
    # --------------------
    op.create_unique_constraint(
        "uq_genres_name",
        "genres",
        ["name"]
    )


def downgrade():
    # GENRES
    op.drop_constraint("uq_genres_name", "genres", type_="unique")

    # DIRECTORS
    op.drop_index("idx_directors_name", table_name="directors")

    # ACTORS
    op.drop_index("idx_actors_name", table_name="actors")

    # MOVIE_RATINGS_SUMMARY
    op.drop_index(
        "idx_movie_ratings_summary_movie_id",
        table_name="movie_ratings_summary"
    )

    # MOVIE_REVIEWS
    op.drop_constraint(
        "uq_movie_reviews_movie_reviewer",
        "movie_reviews",
        type_="unique"
    )
    op.drop_index(
        "idx_movie_reviews_movie_id",
        table_name="movie_reviews"
    )

    # MOVIE_CAST
    op.drop_index("idx_movie_cast_actor_id", table_name="movie_cast")
    op.drop_index("idx_movie_cast_movie_id", table_name="movie_cast")

    # MOVIE_GENRES
    op.drop_index("idx_movie_genres_genre_id", table_name="movie_genres")
    op.drop_index("idx_movie_genres_movie_id", table_name="movie_genres")

    # MOVIES
    op.execute("DROP INDEX IF EXISTS idx_movies_active_release_year")
    op.drop_index("idx_movies_is_deleted", table_name="movies")
    op.drop_index("idx_movies_director_id", table_name="movies")
    op.drop_index("idx_movies_release_year", table_name="movies")