from pydantic import BaseModel
from typing import List, Optional
from uuid import UUID
from app.models.base import ORMBase

class GenreOut(ORMBase):
    id: UUID
    name: str

class DirectorOut(ORMBase):
    id: UUID
    name: str

class CastMemberOut(ORMBase):
    actor_id: UUID
    actor_name: str
    role_name: str
    billing_order: int

class MovieOut(ORMBase):
    id: UUID
    title: str
    release_year: int
    poster_url: Optional[str]
    synopsis: Optional[str]

    class Config:
        from_attributes = True

class MovieDetailOut(MovieOut):
    description: Optional[str]
    backdrop_url: Optional[str]
    director: DirectorOut
    genres: List[GenreOut]
    cast: List[CastMemberOut]
