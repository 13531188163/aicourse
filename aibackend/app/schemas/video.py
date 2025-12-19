from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class Video(BaseModel):
    video_id: int
    title: str
    description: Optional[str] = None
    cover_url: Optional[str] = None
    video_url: str
    duration: Optional[float] = None
    view_count: int = 0
    like_count: int = 0
    category: Optional[str] = None
    created_time: Optional[datetime] = None

    class Config:
        from_attributes = True

class VideoUpload(BaseModel):
    video_url: str
    cover_url: Optional[str] = None
    title: str
    description: Optional[str] = None
    category: Optional[str] = None

class VideoEdit(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    cover_url: Optional[str] = None
    video_url: Optional[str] = None
    category: Optional[str] = None