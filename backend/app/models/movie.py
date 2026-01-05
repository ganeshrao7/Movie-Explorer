import uuid
from sqlalchemy import Column, String, Integer, Text, ForeignKey, DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .base import Base


class Movie(Base):
    __tablename__ = "movies"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title = Column(String(255), nullable=False)
    synopsis = Column(Text)
    release_year = Column(Integer)
    description = Column(Text)
    poster_url = Column(String(500))
    backdrop_url = Column(String(500))
    duration_minutes = Column(Integer)
    language = Column(String(50))
    director_id = Column(UUID(as_uuid=True), ForeignKey("directors.id"), nullable=False)

    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())

    director = relationship("Director", back_populates="movies")
    genres = relationship("Genre", secondary="movie_genres", back_populates="movies")
    cast = relationship("MovieCast", back_populates="movie")
    reviews = relationship(
        "MovieReview", back_populates="movie", cascade="all, delete-orphan"
    )
    rating_summary = relationship(
        "MovieRatingSummary",
        back_populates="movie",
        uselist=False,
        cascade="all, delete-orphan",
    )
