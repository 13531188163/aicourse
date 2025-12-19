from sqlalchemy.orm import Session
from app.models.extension import Notification
from app.utils.response import success_response
from datetime import datetime

async def create_notification(db: Session, user_id: int, type: str, content: str, source_id: str = None):
    """
    创建通知
    """
    notification = Notification(
        user_id=user_id,
        type=type,
        content=content,
        source_id=source_id
    )
    db.add(notification)
    db.commit()
    db.refresh(notification)
    return notification

async def get_notifications(db: Session, user_id: int, page: int, size: int, type: str = None):
    """
    获取消息列表
    """
    query = db.query(Notification).filter(Notification.user_id == user_id)
    
    if type:
        query = query.filter(Notification.type == type)
        
    query = query.order_by(Notification.created_time.desc())
    
    total = query.count()
    notifications = query.offset((page - 1) * size).limit(size).all()
    
    return success_response({
        "total": total,
        "page": page,
        "size": size,
        "notifications": [
            {
                "id": n.id,
                "type": n.type,
                "content": n.content,
                "source_id": n.source_id,
                "is_read": n.is_read,
                "created_time": n.created_time.isoformat() if n.created_time else None
            } for n in notifications
        ]
    })

async def mark_read(db: Session, notification_id: int, user_id: int):
    """
    标记已读
    """
    notification = db.query(Notification).filter(Notification.id == notification_id, Notification.user_id == user_id).first()
    if notification:
        notification.is_read = 1
        db.commit()
    return success_response({})
