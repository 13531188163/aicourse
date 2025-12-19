from pydantic import BaseModel
from typing import Optional

class AnnouncementCreate(BaseModel):
    title: str
    content: str

class AnnouncementResponse(BaseModel):
    id: int
    title: str
    content: str
    publisher_id: int
    created_time: str
