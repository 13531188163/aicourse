from fastapi import APIRouter, Depends, HTTPException, status
from typing import Annotated
from pydantic import BaseModel
from app.schemas.user import UserRegister, UserLogin, UserUpdate, UserProfile
from app.crud import user as user_crud
from app.utils.auth import get_current_user
from app.models.database import SessionLocal
from sqlalchemy.orm import Session
from app.models.user import User

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session, Depends(get_db)]

@router.post("/register", tags=["用户"])
async def register(user_data: UserRegister, db: db_dependency):
    """
    用户注册
    """
    return await user_crud.register(db, user_data)

@router.post("/login", tags=["用户"])
async def login(user_data: UserLogin, db: db_dependency):
    """
    用户登录
    """
    return await user_crud.login(db, user_data)

@router.get("/check-login", tags=["用户"])
async def check_login(current_user: dict = Depends(get_current_user)):
    """
    检查登录状态
    """
    return {"success": True, "data": current_user}

@router.post("/logout", tags=["用户"])
async def logout(db: db_dependency, current_user: dict = Depends(get_current_user)):
    """
    用户登出
    """
    return await user_crud.logout(db, current_user["user_id"])

@router.put("/user/profile", tags=["用户"])
async def update_profile(user_data: UserUpdate, db: db_dependency, current_user: dict = Depends(get_current_user)):
    """
    修改个人信息
    """
    return await user_crud.update_profile(db, current_user["user_id"], user_data)

@router.get("/user/profile", tags=["用户"])
async def get_profile(db: db_dependency, current_user: dict = Depends(get_current_user)):
    """
    获取个人信息
    """
    return await user_crud.get_profile(db, current_user["user_id"])

@router.get("/user/favorites", tags=["用户"])
async def get_favorites(db: db_dependency, current_user: dict = Depends(get_current_user)):
    """
    获取我的收藏列表
    """
    return await user_crud.get_favorites(db, current_user["user_id"])

@router.post("/videos/{video_id}/favorite", tags=["视频"])
async def toggle_favorite(video_id: int, db: db_dependency, current_user: dict = Depends(get_current_user)):
    """
    收藏/取消收藏视频
    """
    return await user_crud.toggle_favorite(db, current_user["user_id"], video_id)