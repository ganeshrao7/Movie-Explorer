from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import movies, actors, directors, genres, reviews
from app.models import (
    base,
    movie,
    actor,
    director,
    genre,
    movie_cast,
    movie_genres,
    movie_review,
    movie_rating_summary,
)

app = FastAPI(
    title="Movie Explorer API",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(movies.router)
app.include_router(actors.router)
app.include_router(directors.router)
app.include_router(genres.router)
app.include_router(reviews.router)
