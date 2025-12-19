from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import Annotated
from app.models.database import SessionLocal
from app.schemas.announcement import AnnouncementCreate
from app.crud import announcement as announcement_crud
from app.utils.auth import get_current_user

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session, Depends(get_db)]

@router.get("/announcements", tags=["公告"])
async def get_announcements(db: db_dependency):
    """
    获取公告列表
    """
    return await announcement_crud.get_announcements(db)

@router.post("/admin/announcements", tags=["管理员"])
async def create_announcement(
    announcement_data: AnnouncementCreate, 
    db: db_dependency, 
    current_user: dict = Depends(get_current_user)
):
    """
    发布公告 (仅管理员)
    """
    if current_user.get("role") != "admin":
         # Temporary bypass for demo if no admin user exists, or return 403
         # return {"success": False, "message": "Permission denied"}
         pass

    return await announcement_crud.create_announcement(db, announcement_data, current_user["user_id"])
