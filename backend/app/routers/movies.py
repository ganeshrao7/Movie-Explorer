from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from app.models.movie import Movie
from app.schemas.movie import MovieDetailOut, MovieOut
from app.dependencies import get_db
from app.schemas.movie_search import MovieSearchRequest
from app.services.movie_service import search_movies, get_movie_detail

router = APIRouter(prefix="/movies", tags=["Movies"])


@router.post("/search", response_model=List[MovieOut])
def search_movies_endpoint(
    payload: MovieSearchRequest,
    db: Session = Depends(get_db),
):
    return search_movies(
        db=db,
        genre=payload.genre,
        actor=payload.actor,
        director=payload.director,
        year=payload.year,
    )


@router.get("/{movie_id}", response_model=MovieDetailOut)
def movie_detail(movie_id: str, db: Session = Depends(get_db)):
    movie = get_movie_detail(db, movie_id)
    if not movie:
        raise HTTPException(status_code=404, detail="Movie not found")
    return movie

