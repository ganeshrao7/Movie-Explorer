from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel

from app.dependencies import get_db
from app.models.movie_review import MovieReview
from app.services.rating_service import update_movie_rating_summary

router = APIRouter(prefix="/reviews", tags=["Reviews"])


class ReviewCreate(BaseModel):
    movie_id: str
    reviewer_name: str
    rating: int
    review: str | None = None


@router.post("")
def add_review(payload: ReviewCreate, db: Session = Depends(get_db)):
    review = MovieReview(**payload.dict())
    db.add(review)
    db.commit()

    update_movie_rating_summary(db, payload.movie_id)
    db.commit()

    return {"status": "review added"}
