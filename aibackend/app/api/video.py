from fastapi import APIRouter, Depends, Query
from typing import Annotated, Optional
from app.crud import video as video_crud
from app.models.database import SessionLocal
from sqlalchemy.orm import Session

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session, Depends(get_db)]

@router.get("/videos", tags=["视频"])
async def get_videos(
    db: db_dependency,
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    category: Optional[str] = Query(None),
    keywords: Optional[str] = Query(None),
    sort_by: str = Query("hot", regex="^(hot|time)$")
):
    """
    获取视频列表
    """
    return await video_crud.get_videos(db, page, size, category, keywords, sort_by)

@router.get("/videos/{video_id}", tags=["视频"])
async def get_video(db: db_dependency, video_id: int):
    """
    获取视频详情
    """
    return await video_crud.get_video(db, video_id)

from app.utils.auth import get_current_user

user_dependency = Annotated[dict, Depends(get_current_user)]

@router.post("/videos/{video_id}/like", tags=["视频"])
async def like_video(
    db: db_dependency, 
    video_id: int,
    user: user_dependency
):
    """
    点赞/取消点赞视频
    """
    return await video_crud.like_video(db, video_id, user["user_id"])

@router.get("/video/my-videos", tags=["视频"])
async def get_my_videos(
    db: db_dependency,
    user: user_dependency,
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100)
):
    """
    获取我的视频
    """
    return await video_crud.get_my_videos(db, user["user_id"], page, size)