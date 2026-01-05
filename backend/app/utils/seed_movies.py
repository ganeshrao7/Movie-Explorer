from sqlalchemy.orm import Session
from app.models.movie import Movie
from app.utils.image_generator import seeded_poster_url, backdrop_url


def seed_movie_images(db: Session):
    movies = db.query(Movie).all()

    for movie in movies:

        movie.poster_url = seeded_poster_url(movie.title)

        movie.backdrop_url = backdrop_url(movie.title)

    db.commit()
