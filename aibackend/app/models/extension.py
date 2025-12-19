from sqlalchemy import Column, Integer, ForeignKey, DateTime, String, Text
from datetime import datetime
from app.models.database import Base

class Favorite(Base):
    __tablename__ = "favorites"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(Integer, nullable=False)
    video_id = Column(Integer, nullable=False)
    created_time = Column(DateTime, default=datetime.utcnow)

class Announcement(Base):
    __tablename__ = "announcements"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String(255), nullable=False)
    content = Column(Text, nullable=False)
    publisher_id = Column(Integer, nullable=False)  # Admin user ID
    created_time = Column(DateTime, default=datetime.utcnow)

class Notification(Base):
    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(Integer, nullable=False, index=True)  # 接收者
    type = Column(String(50), nullable=False)  # system, reply, like_video, like_comment
    content = Column(Text, nullable=False)
    source_id = Column(String(100), nullable=True) # 关联的 video_id 或 comment_id
    is_read = Column(Integer, default=0) # 0: unread, 1: read
    created_time = Column(DateTime, default=datetime.utcnow)
