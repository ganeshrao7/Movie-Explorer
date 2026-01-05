from sqlalchemy.orm import Session, joinedload
from sqlalchemy import select
from app.models.movie import Movie
from app.models.genre import Genre
from app.models.movie_genres import movie_genres
from app.models.movie_cast import MovieCast
from app.models.actor import Actor
from app.models.director import Director
from app.schemas.movie import MovieDetailOut, CastMemberOut
from uuid import UUID
def get_movies(
    db: Session,
    genre: str | None = None,
    actor: str | None = None,
    director: str | None = None,
    year: int | None = None,
):
    stmt = select(Movie).distinct()

    if genre:
        stmt = stmt.join(movie_genres).join(Genre).where(Genre.name == genre)

    if actor:
        stmt = stmt.join(MovieCast).join(Actor).where(Actor.name == actor)

    if director:
        stmt = stmt.join(Movie.director).where(Movie.director.has(name=director))

    if year:
        stmt = stmt.where(Movie.release_year == year)

    return db.scalars(stmt).all()


def get_movie_by_id(db: Session, movie_id: str) -> Movie | None:
    movie = (
        db.query(Movie)
        .options(
            joinedload(Movie.director),
            joinedload(Movie.genres),
            joinedload(Movie.rating_summary),
        )
        .filter(Movie.id == movie_id)
        .first()
    )
    return movie

def search_movies(
    db: Session,
    genre: str | None = None,
    actor: str | None = None,
    director: str | None = None,
    year: int | None = None,
):
    stmt = select(Movie).distinct()

    # Soft delete safety (if enabled)
    if hasattr(Movie, "is_deleted"):
        stmt = stmt.where(Movie.is_deleted == False)

    if genre:
        stmt = (
            stmt.join(movie_genres)
            .join(Genre)
            .where(Genre.name.ilike(f"%{genre}%"))
        )

    if actor:
        stmt = (
            stmt.join(MovieCast)
            .join(Actor)
            .where(Actor.name.ilike(f"%{actor}%"))
        )

    if director:
        stmt = (
            stmt.join(Director)
            .where(Director.name.ilike(f"%{director}%"))
        )

    if year:
        stmt = stmt.where(Movie.release_year == year)

    return db.scalars(stmt).all()

def get_movie_detail(db: Session, movie_id: UUID) -> MovieDetailOut | None:
    movie = db.query(Movie).filter(Movie.id == movie_id).first()
    if not movie:
        return None

    cast_rows = (
        db.query(
            Actor.id.label("actor_id"),
            Actor.name.label("actor_name"),
            
            MovieCast.role_name,
            MovieCast.billing_order,
        )
        .join(MovieCast, MovieCast.actor_id == Actor.id)
        .filter(MovieCast.movie_id == movie_id)
        .order_by(MovieCast.billing_order)
        .all()
    )

    cast = [
        CastMemberOut(
            actor_id=row.actor_id,
            actor_name=row.actor_name,
            role_name=row.role_name,
            billing_order=row.billing_order,
        )
        for row in cast_rows
    ]

    # Build response DTO (do NOT mutate ORM object)
    return MovieDetailOut(
        id=movie.id,
        title=movie.title,
        synopsis=movie.synopsis,
        release_year=movie.release_year,
        description=movie.description,
        poster_url=movie.poster_url,
        backdrop_url=movie.backdrop_url,
        director=movie.director,
        genres=movie.genres,
        rating_summary=getattr(movie, "rating_summary", None),
        cast=cast,
    )