from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class DanmuCreate(BaseModel):
    video_id: int
    content: str
    color: str = "#FFFFFF"
    position: str = "scroll"  # scroll, top, bottom
    time: float  # 视频时间点

class DanmuResponse(BaseModel):
    danmu_id: int
    video_id: int
    user_id: int
    content: str
    color: str
    position: str
    time: float
    created_time: datetime

    class Config:
        from_attributes = True