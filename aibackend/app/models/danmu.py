from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime
from app.models.database import Base

class Danmu(Base):
    __tablename__ = "danmus"

    danmu_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    video_id = Column(Integer, nullable=False)  # 视频ID
    user_id = Column(Integer, nullable=False)  # 发送者ID
    content = Column(String(255), nullable=False)  # 弹幕内容
    color = Column(String(7), default="#FFFFFF")  # 弹幕颜色(十六进制)
    position = Column(String(20), default="scroll")  # 弹幕位置(scroll/top/bottom)
    time = Column(Float, nullable=False)  # 发送时间点(秒)
    created_time = Column(DateTime, default=datetime.utcnow)