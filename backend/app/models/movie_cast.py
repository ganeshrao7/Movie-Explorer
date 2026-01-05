from sqlalchemy import Column, String, Integer, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from .base import Base

class MovieCast(Base):
    __tablename__ = "movie_cast"

    movie_id = Column(UUID(as_uuid=True), ForeignKey("movies.id", ondelete="CASCADE"), primary_key=True)
    actor_id = Column(UUID(as_uuid=True), ForeignKey("actors.id", ondelete="CASCADE"), primary_key=True)
    role_name = Column(String(255))
    billing_order = Column(Integer)

    movie = relationship("Movie", back_populates="cast")
