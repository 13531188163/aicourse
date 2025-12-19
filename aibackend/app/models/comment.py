from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from datetime import datetime
from app.models.database import Base

class Comment(Base):
    __tablename__ = "comments"

    comment_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    video_id = Column(Integer, nullable=False)  # 视频ID
    user_id = Column(Integer, nullable=False)  # 评论者ID
    content = Column(String(1000), nullable=False)  # 评论内容
    like_count = Column(Integer, default=0)  # 点赞数
    parent_id = Column(Integer, nullable=True)  # 父评论ID(用于回复)
    created_time = Column(DateTime, default=datetime.utcnow)
    updated_time = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)