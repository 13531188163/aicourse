from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime
from app.models.database import Base

class Video(Base):
    __tablename__ = "videos"

    video_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String(255), nullable=False)
    description = Column(String(1000), nullable=True)
    cover_url = Column(String(2000), nullable=True)  # 封面图URL
    video_url = Column(String(2000), nullable=False)  # 视频URL
    duration = Column(Float, nullable=True)  # 视频时长(秒)
    view_count = Column(Integer, default=0)  # 播放次数
    like_count = Column(Integer, default=0)  # 点赞数
    category = Column(String(50), nullable=True)  # 分类
    uploader_id = Column(Integer, nullable=True) # 上传者ID (新增)
    created_time = Column(DateTime, default=datetime.utcnow)