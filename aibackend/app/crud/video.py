from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.video import Video
from app.utils.response import success_response, error_response

async def get_videos(db: Session, page: int, size: int, category: str, keywords: str, sort_by: str):
    """
    获取视频列表
    """
    query = db.query(Video)
    
    # 分类筛选
    if category:
        query = query.filter(Video.category == category)
    
    # 关键词搜索
    if keywords:
        query = query.filter(Video.title.contains(keywords) | Video.description.contains(keywords))
    
    # 排序
    if sort_by == "hot":
        query = query.order_by(Video.view_count.desc())
    elif sort_by == "time":
        query = query.order_by(Video.created_time.desc())
    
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

async def get_video(db: Session, video_id: int):
    """
    获取视频详情
    """
    video = db.query(Video).filter(Video.video_id == video_id).first()
    if not video:
        return error_response("视频不存在")
    
    # 增加播放次数
    video.view_count += 1
    db.commit()
    db.refresh(video)
    
    return success_response({
        "video_id": video.video_id,
        "title": video.title,
        "description": video.description,
        "cover_url": video.cover_url,
        "video_url": video.video_url,
        "duration": video.duration,
        "view_count": video.view_count,
        "like_count": video.like_count,
        "category": video.category,
        "uploader_id": video.uploader_id,
        "created_time": video.created_time.isoformat() if video.created_time else None
    })

from app.crud.notification import create_notification

async def like_video(db: Session, video_id: int, user_id: int): # Added user_id
    """
    点赞/取消点赞视频
    """
    video = db.query(Video).filter(Video.video_id == video_id).first()
    if not video:
        return error_response("视频不存在")
    
    # 简单切换点赞状态
    video.like_count += 1
    db.commit()
    db.refresh(video)
    
    # 触发通知
    if video.uploader_id and video.uploader_id != user_id:
        await create_notification(
            db=db, 
            user_id=video.uploader_id, 
            type="like_video", 
            content=f"有人点赞了你的视频: {video.title}", 
            source_id=str(video.video_id)
        )
    
    return success_response({
        "like_count": video.like_count
    })

async def get_my_videos(db: Session, user_id: int, page: int, size: int):
    """
    获取我的视频列表
    """
    query = db.query(Video).filter(Video.uploader_id == user_id)
    query = query.order_by(Video.created_time.desc())
    
    total = query.count()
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
                "uploader_id": v.uploader_id,
                "created_time": v.created_time.isoformat() if v.created_time else None
            } for v in videos
        ]
    })