from logging.config import fileConfig
from sqlalchemy import engine_from_config, pool
from alembic import context

from app.models.base import Base
from app.models.movie import Movie
from app.models.actor import Actor
from app.models.director import Director
from app.models.genre import Genre
from app.models.movie_cast import MovieCast
from app.models.movie_genres import movie_genres
from app.models.movie_review import MovieReview
from app.models.movie_rating_summary import MovieRatingSummary
import os
from dotenv import load_dotenv

load_dotenv()


config = context.config
database_url = os.getenv("DATABASE_URL")

if not database_url:
    raise RuntimeError("DATABASE_URL is not set")

config.set_main_option("sqlalchemy.url", database_url)

fileConfig(config.config_file_name)


target_metadata = Base.metadata

def run_migrations_online():
    connectable = engine_from_config(
        config.get_section(config.config_ini_section),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()

run_migrations_online()
