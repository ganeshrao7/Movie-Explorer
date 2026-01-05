from sqlalchemy.orm import DeclarativeBase
from uuid import UUID
from pydantic import BaseModel, ConfigDict

class Base(DeclarativeBase):
    pass

class ORMBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)
