from sqlalchemy.orm import Session
from sqlalchemy import and_, or_
from app.models.video import Video
from app.models.danmu import Danmu
from app.models.comment import Comment
from app.utils.response import success_response, error_response
from datetime import datetime
import re

def is_valid_url(url: str) -> bool:
    """
    验证 URL 是否合法
    """
    regex = re.compile(
        r'^https?://'  # http:// 或 https://
        r'(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+[A-Z]{2,6}\.?|'  # 域名
        r'localhost|'  # localhost
        r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})'  # IP
        r'(?::\d+)?'  # 可选端口
        r'(?:/?|[/?]\S+)$', re.IGNORECASE)
    return url is not None and regex.search(url) is not None

async def upload_video(db: Session, video_data, user_id: int):
    """
    上传视频
    """
    # 验证视频 URL 是否为合法的网络 URL
    # if not is_valid_url(video_data.video_url):
    #     return error_response("视频 URL 格式不正确")
    
    # 创建新视频
    new_video = Video(
        title=video_data.title,
        description=video_data.description,
        cover_url=video_data.cover_url,
        video_url=video_data.video_url,
        category=video_data.category,
        duration=video_data.duration,
        uploader_id=user_id # Save uploader_id
    )
    
    db.add(new_video)
    db.commit()
    db.refresh(new_video)
    
    return success_response({
        "video_id": new_video.video_id,
        "created_time": new_video.created_time.isoformat() if new_video.created_time else None,
        "uploader_id": new_video.uploader_id
    })

async def edit_video(db: Session, video_id: int, video_data, user_id: int):
    """
    编辑视频信息
    """
    video = db.query(Video).filter(Video.video_id == video_id).first()
    
    if not video:
        return error_response("视频不存在")
    
    # 如果提供了新的视频 URL，验证其格式
    if video_data.video_url and not is_valid_url(video_data.video_url):
        return error_response("视频 URL 格式不正确")
    
    # 更新视频信息
    if video_data.title is not None:
        video.title = video_data.title
    if video_data.description is not None:
        video.description = video_data.description
    if video_data.cover_url is not None:
        video.cover_url = video_data.cover_url
    if video_data.video_url is not None:
        video.video_url = video_data.video_url
    if video_data.category is not None:
        video.category = video_data.category
    
    video.updated_time = datetime.utcnow()
    
    db.commit()
    db.refresh(video)
    
    return success_response({
        "video_id": video.video_id,
        "updated_time": video.updated_time.isoformat() if hasattr(video, 'updated_time') and video.updated_time else datetime.utcnow().isoformat()
    })

async def delete_video(db: Session, video_id: int, user_id: int):
    """
    删除视频及其关联数据
    """
    video = db.query(Video).filter(Video.video_id == video_id).first()
    
    if not video:
        return error_response("视频不存在")
    
    # 删除该视频相关的弹幕
    db.query(Danmu).filter(Danmu.video_id == video_id).delete()
    
    # 删除该视频相关的评论
    db.query(Comment).filter(Comment.video_id == video_id).delete()
    
    # 删除视频本身
    db.delete(video)
    db.commit()
    
    return success_response({})

async def get_admin_videos(db: Session, page: int, size: int, category: str, keywords: str, start_date: str, end_date: str):
    """
    批量查询/筛选视频
    """
    query = db.query(Video)
    
    # 分类筛选
    if category:
        query = query.filter(Video.category == category)
    
    # 关键词搜索
    if keywords:
        query = query.filter(or_(
            Video.title.contains(keywords),
            Video.description.contains(keywords)
        ))
    
    # 日期筛选
    if start_date:
        start_datetime = datetime.strptime(start_date, "%Y-%m-%d")
        query = query.filter(Video.created_time >= start_datetime)
    
    if end_date:
        end_datetime = datetime.strptime(end_date, "%Y-%m-%d")
        query = query.filter(Video.created_time <= end_datetime)
    
    # 计算总数
    total = query.count()
    
    # 分页
    videos = query.offset((page - 1) * size).limit(size).all()
    
    return success_response({
        "total": total,
        "page": page,
        "size": size,
        "videos": [
            {
                "video_id": v.video_id,
                "title": v.title,
                "description": v.description,
                "cover_url": v.cover_url,
                "video_url": v.video_url,
                "duration": v.duration,
                "view_count": v.view_count,
                "like_count": v.like_count,
                "category": v.category,
                "created_time": v.created_time.isoformat() if v.created_time else None
            } for v in videos
        ]
    })

async def batch_delete_videos(db: Session, video_ids: list[int], user_id: int):
    """
    批量删除视频
    """
    # 删除这些视频相关的弹幕
    db.query(Danmu).filter(Danmu.video_id.in_(video_ids)).delete()
    
    # 删除这些视频相关的评论
    db.query(Comment).filter(Comment.video_id.in_(video_ids)).delete()
    
    # 删除视频本身
    deleted_count = db.query(Video).filter(Video.video_id.in_(video_ids)).delete()
    
    db.commit()
    
    return success_response({
        "deleted_count": deleted_count
    })

async def correct_video_stats(db: Session, stats_data):
    """
    修正视频统计数据
    """
    video = db.query(Video).filter(Video.video_id == stats_data.video_id).first()
    
    if not video:
        return error_response("视频不存在")
    
    # 更新统计数据
    if stats_data.view_count is not None:
        video.view_count = stats_data.view_count
    if stats_data.like_count is not None:
        video.like_count = stats_data.like_count
    
    db.commit()
    db.refresh(video)
    
    return success_response({
        "video_id": video.video_id,
        "view_count": video.view_count,
        "like_count": video.like_count
    })

from app.models.user import User

async def get_users(db: Session, page: int, size: int):
    """
    获取用户列表
    """
    query = db.query(User).order_by(User.created_time.desc())
    total = query.count()
    users = query.offset((page - 1) * size).limit(size).all()
    
    return success_response({
        "total": total,
        "page": page,
        "size": size,
        "users": [
            {
                "user_id": u.user_id,
                "username": u.username,
                "email": u.email,
                "role": u.role,
                "status": getattr(u, 'status', 'active'),
                "created_time": u.created_time.isoformat()
            } for u in users
        ]
    })

async def update_user_status(db: Session, user_id: int, status_data):
    """
    更新用户状态
    """
    user = db.query(User).filter(User.user_id == user_id).first()
    if not user:
        return error_response("用户不存在")
        
    user.status = status_data.status
    db.commit()
    return success_response({"status": user.status})

async def get_system_stats(db: Session):
    """
    获取全站统计数据
    """
    total_users = db.query(User).count()
    total_videos = db.query(Video).count()
    total_comments = db.query(Comment).count()
    total_danmus = db.query(Danmu).count()
    
    return success_response({
        "total_users": total_users,
        "total_videos": total_videos,
        "total_comments": total_comments,
        "total_danmus": total_danmus
    })