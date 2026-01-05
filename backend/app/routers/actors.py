from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text

from app.dependencies import get_db
from app.schemas.actor import ActorProfileOut
from app.models.actor import Actor
from app.models.movie_cast import MovieCast
from app.models.movie import Movie

router = APIRouter(prefix="/actors", tags=["Actors"])


@router.get("/health-check", tags=["Health"])
def health_check(db: Session = Depends(get_db)):
    response = db.execute(text("SELECT version();"))
    return {"status": "ok", "db_version": response.scalar()}


@router.get("/{actor_id}", response_model=ActorProfileOut)
def actor_profile(actor_id: str, db: Session = Depends(get_db)):
    actor = db.get(Actor, actor_id)
    if not actor:
        raise HTTPException(status_code=404, detail="Actor not found")

    movies = (
        db.query(Movie).join(MovieCast).filter(MovieCast.actor_id == actor.id).all()
    )

    actor.movies = movies
    return actor
