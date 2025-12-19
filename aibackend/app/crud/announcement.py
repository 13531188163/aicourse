from sqlalchemy.orm import Session
from app.models.extension import Announcement
from app.utils.response import success_response, error_response
from datetime import datetime

async def create_announcement(db: Session, announcement_data, user_id: int):
    """
    发布公告
    """
    new_announcement = Announcement(
        title=announcement_data.title,
        content=announcement_data.content,
        publisher_id=user_id
    )
    
    db.add(new_announcement)
    db.commit()
    db.refresh(new_announcement)
    
    return success_response({
        "id": new_announcement.id,
        "created_time": new_announcement.created_time.isoformat()
    })

async def get_announcements(db: Session):
    """
    获取公告列表
    """
    announcements = db.query(Announcement).order_by(Announcement.created_time.desc()).all()
    
    return success_response({
        "announcements": [
            {
                "id": a.id,
                "title": a.title,
                "content": a.content,
                "publisher_id": a.publisher_id,
                "created_time": a.created_time.isoformat()
            } for a in announcements
        ]
    })
