from fastapi import APIRouter
from . import user, video, danmu, comment, admin, announcement, upload, notification

router = APIRouter()

# 用户相关路由
router.include_router(user.router)

# 视频相关路由
router.include_router(video.router)

# 弹幕相关路由
router.include_router(danmu.router)

# 评论相关路由
router.include_router(comment.router)

# 管理员相关路由
router.include_router(admin.router)

# 公告相关路由
router.include_router(announcement.router)

# 上传相关路由
router.include_router(upload.router)

# 消息通知路由
router.include_router(notification.router)