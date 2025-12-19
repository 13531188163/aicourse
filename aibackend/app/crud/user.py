from sqlalchemy.orm import Session
from app.models.user import User
from app.models.extension import Favorite
from app.models.video import Video
from app.utils.security import hash_password, verify_password, create_access_token
from app.utils.response import success_response, error_response
from datetime import datetime, timedelta
import uuid

async def register(db: Session, user_data):
    """
    用户注册
    """
    # 检查用户名是否已存在
    existing_user = db.query(User).filter(User.username == user_data.username).first()
    if existing_user:
        return error_response("用户名已存在")
    
    # 创建新用户
    hashed_pwd = hash_password(user_data.password)
    
    # 数据库存储的 token (UUID)
    db_token = str(uuid.uuid4())
    token_expire = datetime.utcnow() + timedelta(days=7)
    
    new_user = User(
        username=user_data.username,
        password=hashed_pwd,
        login_token=db_token,
        token_expire=token_expire,
        role="user"
    )
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    # 生成 JWT token 返回给前端
    access_token = create_access_token(
        data={"user_id": new_user.user_id, "username": new_user.username, "role": new_user.role},
        expires_delta=timedelta(days=7)
    )
    
    return success_response({
        "user_id": new_user.user_id,
        "username": new_user.username,
        "login_token": access_token
    })

async def login(db: Session, user_data):
    """
    用户登录
    """
    user = db.query(User).filter(User.username == user_data.username).first()
    if not user or not verify_password(user_data.password, user.password):
        return error_response("用户名或密码错误")
    
    # 更新数据库 token (UUID)
    db_token = str(uuid.uuid4())
    token_expire = datetime.utcnow() + timedelta(days=7)
    
    user.login_token = db_token
    user.token_expire = token_expire
    db.commit()
    
    # 生成 JWT token 返回给前端
    access_token = create_access_token(
        data={"user_id": user.user_id, "username": user.username, "role": user.role or "user"},
        expires_delta=timedelta(days=7)
    )
    
    return success_response({
        "user_id": user.user_id,
        "username": user.username,
        "role": user.role or "user",
        "login_token": access_token
    })

async def logout(db: Session, user_id: int):
    """
    用户登出
    """
    user = db.query(User).filter(User.user_id == user_id).first()
    if user:
        user.login_token = None
        user.token_expire = None
        db.commit()
    
    return success_response({})

async def update_profile(db: Session, user_id: int, user_data):
    """
    修改个人信息
    """
    user = db.query(User).filter(User.user_id == user_id).first()
    if not user:
        return error_response("用户不存在")
        
    if user_data.email is not None:
        user.email = user_data.email
    if user_data.avatar_url is not None:
        user.avatar_url = user_data.avatar_url
    if user_data.bio is not None:
        user.bio = user_data.bio
        
    user.updated_time = datetime.utcnow()
    db.commit()
    
    return success_response({
        "user_id": user.user_id,
        "updated_time": user.updated_time.isoformat()
    })

async def get_profile(db: Session, user_id: int):
    """
    获取个人信息
    """
    user = db.query(User).filter(User.user_id == user_id).first()
    if not user:
        return error_response("用户不存在")
        
    return success_response({
        "user_id": user.user_id,
        "username": user.username,
        "email": user.email,
        "avatar_url": user.avatar_url,
        "bio": user.bio,
        "role": user.role,
        "created_time": user.created_time.isoformat()
    })

async def get_favorites(db: Session, user_id: int):
    """
    获取收藏列表
    """
    favorites = db.query(Favorite, Video).join(Video, Favorite.video_id == Video.video_id).filter(Favorite.user_id == user_id).order_by(Favorite.created_time.desc()).all()
    
    result = []
    for fav, video in favorites:
        result.append({
            "favorite_id": fav.id,
            "video_id": video.video_id,
            "title": video.title,
            "cover_url": video.cover_url,
            "duration": video.duration,
            "created_at": fav.created_time.isoformat()
        })
        
    return success_response({
        "favorites": result
    })

async def toggle_favorite(db: Session, user_id: int, video_id: int):
    """
    收藏/取消收藏
    """
    existing_fav = db.query(Favorite).filter(Favorite.user_id == user_id, Favorite.video_id == video_id).first()
    
    if existing_fav:
        db.delete(existing_fav)
        db.commit()
        return success_response({"status": "removed"})
    else:
        new_fav = Favorite(user_id=user_id, video_id=video_id)
        db.add(new_fav)
        db.commit()
        return success_response({"status": "added"})