from fastapi import APIRouter, Depends, Query
from typing import Annotated, Optional
from pydantic import BaseModel
from app.schemas.video import Video
from app.schemas.admin import UserStatusUpdate
from app.crud import admin as admin_crud
from app.utils.auth import get_current_user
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

class VideoUpload(BaseModel):
    video_url: str
    cover_url: Optional[str] = None
    title: str
    description: Optional[str] = None
    category: Optional[str] = None
    duration: Optional[int] = 0

class VideoEdit(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    cover_url: Optional[str] = None
    video_url: Optional[str] = None
    category: Optional[str] = None

class VideoBatchDelete(BaseModel):
    video_ids: list[int]

class VideoStatsCorrect(BaseModel):
    video_id: int
    view_count: Optional[int] = None
    like_count: Optional[int] = None

@router.post("/admin/video/upload", tags=["管理员"])
async def upload_video(
    db: db_dependency,
    video_data: VideoUpload,
    current_user: dict = Depends(get_current_user)
):
    """
    上传视频（仅后端支持）
    """
    return await admin_crud.upload_video(db, video_data, current_user["user_id"])

@router.put("/admin/video/edit/{video_id}", tags=["管理员"])
async def edit_video(
    db: db_dependency,
    video_id: int,
    video_data: VideoEdit,
    current_user: dict = Depends(get_current_user)
):
    """
    编辑视频信息（仅后端支持）
    """
    return await admin_crud.edit_video(db, video_id, video_data, current_user["user_id"])

@router.delete("/admin/video/delete/{video_id}", tags=["管理员"])
async def delete_video(
    db: db_dependency,
    video_id: int,
    current_user: dict = Depends(get_current_user)
):
    """
    删除视频及其关联数据（仅后端支持）
    """
    return await admin_crud.delete_video(db, video_id, current_user["user_id"])

@router.get("/admin/videos", tags=["管理员"])
async def get_admin_videos(
    db: db_dependency,
    current_user: dict = Depends(get_current_user),
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    category: Optional[str] = Query(None),
    keywords: Optional[str] = Query(None),
    start_date: Optional[str] = Query(None),
    end_date: Optional[str] = Query(None)
):
    """
    批量查询/筛选视频（仅后端支持）
    """
    return await admin_crud.get_admin_videos(db, page, size, category, keywords, start_date, end_date)

@router.delete("/admin/video/batch-delete", tags=["管理员"])
async def batch_delete_videos(
    db: db_dependency,
    video_ids: VideoBatchDelete,
    current_user: dict = Depends(get_current_user)
):
    """
    批量删除视频（仅后端支持）
    """
    return await admin_crud.batch_delete_videos(db, video_ids.video_ids, current_user["user_id"])

@router.put("/admin/video/stats/correct", tags=["管理员"])
async def correct_video_stats(
    db: db_dependency,
    stats_data: VideoStatsCorrect,
    current_user: dict = Depends(get_current_user)
):
    """
    修正视频统计数据（仅后端支持）
    """
    return await admin_crud.correct_video_stats(db, stats_data)

@router.get("/admin/users", tags=["管理员"])
async def get_users(
    db: db_dependency,
    current_user: dict = Depends(get_current_user),
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100)
):
    """
    获取用户列表
    """
    return await admin_crud.get_users(db, page, size)

@router.put("/admin/users/{user_id}/status", tags=["管理员"])
async def update_user_status(
    db: db_dependency,
    user_id: int,
    status_data: UserStatusUpdate,
    current_user: dict = Depends(get_current_user)
):
    """
    修改用户状态
    """
    return await admin_crud.update_user_status(db, user_id, status_data)

@router.get("/admin/stats", tags=["管理员"])
async def get_system_stats(
    db: db_dependency,
    current_user: dict = Depends(get_current_user)
):
    """
    获取系统统计数据
    """
    return await admin_crud.get_system_stats(db)