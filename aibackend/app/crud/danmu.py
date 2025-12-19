from sqlalchemy.orm import Session
from app.models.danmu import Danmu
from app.utils.response import success_response, error_response
from datetime import datetime

async def get_danmus(db: Session, video_id: int, start_time: float, end_time: float):
    """
    按时间点获取弹幕
    """
    query = db.query(Danmu).filter(Danmu.video_id == video_id)
    
    if start_time is not None and end_time is not None:
        query = query.filter(Danmu.time >= start_time, Danmu.time <= end_time)
    elif start_time is not None:
        query = query.filter(Danmu.time >= start_time)
    elif end_time is not None:
        query = query.filter(Danmu.time <= end_time)
    
    danmus = query.all()
    
    return success_response({
        "danmus": [
            {
                "danmu_id": d.danmu_id,
                "content": d.content,
                "color": d.color,
                "position": d.position,
                "time": d.time,
                "user_id": d.user_id,
                "created_time": d.created_time.isoformat() if d.created_time else None
            } for d in danmus
        ]
    })

async def create_danmu(db: Session, danmu_data, user_id: int):
    """
    发送弹幕
    """
    # 这里可以加入频率检查和敏感词过滤逻辑
    new_danmu = Danmu(
        video_id=danmu_data.video_id,
        user_id=user_id,
        content=danmu_data.content,
        color=danmu_data.color,
        position=danmu_data.position,
        time=danmu_data.time
    )
    
    db.add(new_danmu)
    db.commit()
    db.refresh(new_danmu)
    
    return success_response({
        "danmu_id": new_danmu.danmu_id,
        "created_time": new_danmu.created_time.isoformat() if new_danmu.created_time else None
    })

async def delete_danmu(db: Session, danmu_id: int, user_id: int):
    """
    删除弹幕
    """
    danmu = db.query(Danmu).filter(Danmu.danmu_id == danmu_id).first()
    
    if not danmu:
        return error_response("弹幕不存在")
    
    if danmu.user_id != user_id:
        return error_response("只能删除自己的弹幕")
    
    db.delete(danmu)
    db.commit()
    
    return success_response({})