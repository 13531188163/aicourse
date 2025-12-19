from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from app.models.database import Base

class User(Base):
    __tablename__ = "users"

    user_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    password = Column(String(255), nullable=False)  # 加密后的密码
    email = Column(String(100), nullable=True)  # 邮箱
    avatar_url = Column(String(500), nullable=True)  # 头像URL
    bio = Column(String(500), nullable=True)  # 个人简介
    role = Column(String(20), default="user")  # 角色: user/admin
    status = Column(String(20), default="active")  # 状态: active/banned
    login_token = Column(String(255), unique=True, nullable=True)  # 登录凭证
    token_expire = Column(DateTime, nullable=True)  # 凭证过期时间
    created_time = Column(DateTime, default=datetime.utcnow)
    updated_time = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)