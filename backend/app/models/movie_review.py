import uuid
from sqlalchemy import Column, String, Integer, Text, DateTime, ForeignKey, CheckConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .base import Base

class MovieReview(Base):
    __tablename__ = "movie_reviews"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    movie_id = Column(UUID(as_uuid=True), ForeignKey("movies.id", ondelete="CASCADE"), nullable=False)

    reviewer_name = Column(String(100), nullable=False)
    rating = Column(Integer, nullable=False)
    review = Column(Text)

    created_at = Column(DateTime, server_default=func.now())

    __table_args__ = (
        CheckConstraint("rating BETWEEN 1 AND 10", name="chk_movie_review_rating"),
    )

    movie = relationship("Movie", back_populates="reviews")
