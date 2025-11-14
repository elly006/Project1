from pydantic import BaseModel
from typing import Optional
from uuid import UUID

class Book(BaseModel):
    id: Optional[UUID]
    title: str
    author: str
    description: Optional[str] = None
