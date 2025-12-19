from fastapi import APIRouter, Depends, Query
from typing import Annotated, Optional
from app.crud import notification as notification_crud
from app.models.database import SessionLocal
from sqlalchemy.orm import Session
from app.utils.auth import get_current_user

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session, Depends(get_db)]
user_dependency = Annotated[dict, Depends(get_current_user)]

@router.get("/notifications", tags=["消息通知"])
async def get_notifications(
    db: db_dependency,
    user: user_dependency,
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=50),
    type: Optional[str] = Query(None)
):
    """
    获取消息列表
    """
    return await notification_crud.get_notifications(db, user["user_id"], page, size, type)

@router.put("/notifications/{id}/read", tags=["消息通知"])
async def mark_read(
    db: db_dependency,
    user: user_dependency,
    id: int
):
    """
    标记消息已读
    """
    return await notification_crud.mark_read(db, id, user["user_id"])
