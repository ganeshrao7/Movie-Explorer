import uuid
from sqlalchemy import Column, String, Date, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from .base import Base

class Director(Base):
    __tablename__ = "directors"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(255), nullable=False)
    birth_date = Column(Date)
    nationality = Column(String(100))
    bio = Column(Text)

    movies = relationship("Movie", back_populates="director")
