from pydantic import BaseModel
from typing import Optional


class MovieSearchRequest(BaseModel):
    genre: Optional[str] = None
    actor: Optional[str] = None
    director: Optional[str] = None
    year: Optional[int] = None
