from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class CommentCreate(BaseModel):
    video_id: int
    content: str
    parent_id: Optional[int] = None

class CommentUpdate(BaseModel):
    content: str

class CommentResponse(BaseModel):
    comment_id: int
    video_id: int
    user_id: int
    content: str
    like_count: int
    parent_id: Optional[int] = None
    created_time: datetime
    updated_time: Optional[datetime] = None

    class Config:
        from_attributes = True