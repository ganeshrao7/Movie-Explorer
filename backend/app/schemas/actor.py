from uuid import UUID
from typing import List
from pydantic import BaseModel


class ActorMovieOut(BaseModel):
    id: UUID
    title: str
    release_year: int

    class Config:
        from_attributes = True


class ActorProfileOut(BaseModel):
    id: UUID
    name: str
    nationality: str | None
    movies: List[ActorMovieOut]

    class Config:
        from_attributes = True
