from fastapi import APIRouter, Depends, Query
from typing import Annotated, Optional
from pydantic import BaseModel
from app.schemas.comment import CommentCreate, CommentUpdate
from app.crud import comment as comment_crud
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

@router.get("/comments/{video_id}", tags=["评论"])
async def get_comments(
    db: db_dependency,
    video_id: int,
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=50),
    parent_id: Optional[int] = Query(None)
):
    """
    获取视频评论列表
    """
    return await comment_crud.get_comments(db, video_id, page, size, parent_id)

@router.post("/comments", tags=["评论"])
async def create_comment(
    db: db_dependency,
    comment_data: CommentCreate,
    current_user: dict = Depends(get_current_user)
):
    """
    发表评论
    """
    return await comment_crud.create_comment(db, comment_data, current_user["user_id"])

@router.put("/comments/{comment_id}", tags=["评论"])
async def update_comment(
    db: db_dependency,
    comment_id: int,
    comment_data: CommentUpdate,
    current_user: dict = Depends(get_current_user)
):
    """
    更新评论
    """
    return await comment_crud.update_comment(db, comment_id, comment_data, current_user["user_id"])

@router.delete("/comments/{comment_id}", tags=["评论"])
async def delete_comment(
    db: db_dependency,
    comment_id: int,
    current_user: dict = Depends(get_current_user)
):
    """
    删除评论
    """
    return await comment_crud.delete_comment(db, comment_id, current_user["user_id"])

@router.post("/comments/{comment_id}/like", tags=["评论"])
async def like_comment(
    db: db_dependency,
    comment_id: int,
    current_user: dict = Depends(get_current_user)
):
    """
    点赞/取消点赞评论
    """
    return await comment_crud.like_comment(db, comment_id, current_user["user_id"])