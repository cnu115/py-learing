from pydantic import BaseModel
from typing import Optional

class Item(BaseModel):
    title: str
    description: str
    content: str
    tags: Optional[list] = []

class ItemUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    content: Optional[str] = None
    tags: Optional[list] = None

class ItemResponse(BaseModel):
    id: str
    title: str
    description: str
    content: str
    tags: list
    sentiment: Optional[str] = None
    
    class Config:
        from_attributes = True
