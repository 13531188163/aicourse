from fastapi import APIRouter, Depends, Query
from typing import Annotated
from pydantic import BaseModel
from app.schemas.danmu import DanmuCreate
from app.crud import danmu as danmu_crud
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

class DanmuQuery(BaseModel):
    start_time: float = Query(0, ge=0)
    end_time: float = Query(ge=0)

@router.get("/danmus/{video_id}", tags=["弹幕"])
async def get_danmus(
    db: db_dependency,
    video_id: int,
    start_time: float = Query(0, ge=0),
    end_time: float = Query(ge=0)
):
    """
    按时间点获取弹幕
    """
    return await danmu_crud.get_danmus(db, video_id, start_time, end_time)

@router.post("/danmus", tags=["弹幕"])
async def create_danmu(
    db: db_dependency,
    danmu_data: DanmuCreate,
    current_user: dict = Depends(get_current_user)
):
    """
    发送弹幕
    """
    return await danmu_crud.create_danmu(db, danmu_data, current_user["user_id"])

@router.delete("/danmus/{danmu_id}", tags=["弹幕"])
async def delete_danmu(
    db: db_dependency,
    danmu_id: int,
    current_user: dict = Depends(get_current_user)
):
    """
    删除弹幕
    """
    return await danmu_crud.delete_danmu(db, danmu_id, current_user["user_id"])