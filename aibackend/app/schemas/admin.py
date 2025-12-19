from pydantic import BaseModel
from typing import List, Optional

class UserStatusUpdate(BaseModel):
    status: str  # active / banned

class SystemStats(BaseModel):
    total_users: int
    total_videos: int
    total_comments: int
    total_danmus: int
