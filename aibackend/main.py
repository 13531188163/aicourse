from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from sqladmin import Admin
from app.api import routes
from app.core import config
from app.models.database import engine, Base
from app.admin_ui import UserAdmin, VideoAdmin, DanmuAdmin, CommentAdmin, AnnouncementAdmin, FavoriteAdmin
import uvicorn
import asyncio
import os

from pathlib import Path

# 创建数据库表
Base.metadata.create_all(bind=engine)

# Use absolute path for uploads directory
BASE_DIR = Path(__file__).resolve().parent
UPLOAD_DIR = BASE_DIR / "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# 创建 FastAPI 应用实例
app = FastAPI(
    title="弹幕视频分享网站 API",
    description="基于 FastAPI 的弹幕视频分享网站后端接口",
    version="1.0.0"
)

# 初始化 Admin
admin = Admin(app, engine)
admin.add_view(UserAdmin)
admin.add_view(VideoAdmin)
admin.add_view(DanmuAdmin)
admin.add_view(CommentAdmin)
admin.add_view(AnnouncementAdmin)
admin.add_view(FavoriteAdmin)

# 添加 CORS 中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 在生产环境中应更具体地配置
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 包含 API 路由
app.include_router(routes.router, prefix="/api", tags=["api"])

# 静态文件服务（用于视频/封面等资源）
# 将本地 uploads 目录映射到 /static
app.mount("/static", StaticFiles(directory=str(UPLOAD_DIR)), name="static")

# 根路径
@app.get("/")
def read_root():
    return {"message": "欢迎使用弹幕视频分享网站 API"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
