from sqlalchemy.orm import Session
from app.models.comment import Comment
from app.models.user import User
from app.utils.response import success_response, error_response
from datetime import datetime
from app.crud.notification import create_notification

async def get_comments(db: Session, video_id: int, page: int, size: int, parent_id: int):
    """
    获取视频评论列表
    """
    query = db.query(Comment, User.username).join(User, Comment.user_id == User.user_id).filter(Comment.video_id == video_id)
    
    if parent_id is not None:
        query = query.filter(Comment.parent_id == parent_id)
    # Remove default filter to allow all comments (including replies) to be fetched
    # else:
    #    # 只获取顶级评论，不包括回复
    #    query = query.filter(Comment.parent_id.is_(None))
    
    # 按时间倒序排列
    query = query.order_by(Comment.created_time.desc())
    
    # 计算总数
    total = query.count()
    
    # 分页
    results = query.offset((page - 1) * size).limit(size).all()
    
    return success_response({
        "total": total,
        "page": page,
        "size": size,
        "comments": [
            {
                "comment_id": c.comment_id,
                "content": c.content,
                "user_id": c.user_id,
                "username": username,
                "like_count": c.like_count,
                "parent_id": c.parent_id,
                "created_time": c.created_time.isoformat() if c.created_time else None,
                "updated_time": c.updated_time.isoformat() if c.updated_time else None
            } for c, username in results
        ]
    })

async def create_comment(db: Session, comment_data, user_id: int):
    """
    发表评论
    """
    new_comment = Comment(
        video_id=comment_data.video_id,
        user_id=user_id,
        content=comment_data.content,
        parent_id=comment_data.parent_id
    )
    
    db.add(new_comment)
    db.commit()
    db.refresh(new_comment)

    # 触发通知：如果是回复
    if new_comment.parent_id:
        parent_comment = db.query(Comment).filter(Comment.comment_id == new_comment.parent_id).first()
        if parent_comment and parent_comment.user_id != user_id:
            await create_notification(
                db=db,
                user_id=parent_comment.user_id,
                type="reply",
                content=f"有人回复了你的评论: {new_comment.content[:20]}...",
                source_id=str(new_comment.video_id)
            )
    
    return success_response({
        "comment_id": new_comment.comment_id,
        "created_time": new_comment.created_time.isoformat() if new_comment.created_time else None
    })

async def update_comment(db: Session, comment_id: int, comment_data, user_id: int):
    """
    更新评论
    """
    comment = db.query(Comment).filter(Comment.comment_id == comment_id).first()
    
    if not comment:
        return error_response("评论不存在")
    
    if comment.user_id != user_id:
        return error_response("只能编辑自己的评论")
    
    comment.content = comment_data.content
    comment.updated_time = datetime.utcnow()
    
    db.commit()
    db.refresh(comment)
    
    return success_response({
        "comment_id": comment.comment_id,
        "updated_time": comment.updated_time.isoformat() if comment.updated_time else None
    })

async def delete_comment(db: Session, comment_id: int, user_id: int):
    """
    删除评论
    """
    comment = db.query(Comment).filter(Comment.comment_id == comment_id).first()
    
    if not comment:
        return error_response("评论不存在")
    
    if comment.user_id != user_id:
        return error_response("只能删除自己的评论")
    
    db.delete(comment)
    db.commit()
    
    return success_response({})

async def like_comment(db: Session, comment_id: int, user_id: int):
    """
    点赞/取消点赞评论
    """
    comment = db.query(Comment).filter(Comment.comment_id == comment_id).first()
    
    if not comment:
        return error_response("评论不存在")
    
    # 简单切换点赞状态
    comment.like_count += 1
    db.commit()
    db.refresh(comment)

    # 触发通知
    if comment.user_id != user_id:
        await create_notification(
            db=db,
            user_id=comment.user_id,
            type="like_comment",
            content=f"有人点赞了你的评论: {comment.content[:20]}...",
            source_id=str(comment.video_id)
        )
    
    return success_response({
        "like_count": comment.like_count
    })