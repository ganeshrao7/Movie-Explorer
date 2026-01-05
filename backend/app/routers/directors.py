from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.dependencies import get_db
from app.models.director import Director

router = APIRouter(prefix="/directors", tags=["Directors"])


@router.get("/{director_id}")
def director_profile(director_id: str, db: Session = Depends(get_db)):
    director = db.get(Director, director_id)
    if not director:
        raise HTTPException(status_code=404, detail="Director not found")
    return director
