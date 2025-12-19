from sqladmin import ModelView
from app.models.user import User
from app.models.video import Video
from app.models.danmu import Danmu
from app.models.comment import Comment
from app.models.extension import Announcement, Favorite

class UserAdmin(ModelView, model=User):
    name = "用户"
    name_plural = "用户管理"
    column_list = [User.user_id, User.username, User.email, User.role, User.status, User.created_time]
    column_labels = {
        User.user_id: "用户ID",
        User.username: "用户名",
        User.email: "邮箱",
        User.role: "角色",
        User.status: "状态",
        User.created_time: "注册时间"
    }
    column_searchable_list = [User.username, User.email]
    column_sortable_list = [User.user_id, User.created_time]
    icon = "fa-solid fa-user"

class VideoAdmin(ModelView, model=Video):
    name = "视频"
    name_plural = "视频管理"
    column_list = [Video.video_id, Video.title, Video.category, Video.view_count, Video.like_count, Video.created_time]
    column_labels = {
        Video.video_id: "视频ID",
        Video.title: "标题",
        Video.category: "分类",
        Video.view_count: "播放量",
        Video.like_count: "点赞数",
        Video.created_time: "发布时间"
    }
    column_searchable_list = [Video.title, Video.description]
    column_sortable_list = [Video.video_id, Video.view_count, Video.created_time]
    icon = "fa-solid fa-video"

class DanmuAdmin(ModelView, model=Danmu):
    name = "弹幕"
    name_plural = "弹幕管理"
    column_list = [Danmu.danmu_id, Danmu.content, Danmu.video_id, Danmu.user_id, Danmu.time, Danmu.created_time]
    column_labels = {
        Danmu.danmu_id: "弹幕ID",
        Danmu.content: "内容",
        Danmu.video_id: "视频ID",
        Danmu.user_id: "发送者ID",
        Danmu.time: "时间点(秒)",
        Danmu.created_time: "发送时间"
    }
    column_searchable_list = [Danmu.content]
    column_sortable_list = [Danmu.danmu_id, Danmu.created_time]
    icon = "fa-solid fa-comment-dots"

class CommentAdmin(ModelView, model=Comment):
    name = "评论"
    name_plural = "评论管理"
    column_list = [Comment.comment_id, Comment.content, Comment.video_id, Comment.user_id, Comment.created_time]
    column_labels = {
        Comment.comment_id: "评论ID",
        Comment.content: "内容",
        Comment.video_id: "视频ID",
        Comment.user_id: "评论者ID",
        Comment.created_time: "评论时间"
    }
    column_searchable_list = [Comment.content]
    column_sortable_list = [Comment.comment_id, Comment.created_time]
    icon = "fa-solid fa-comments"

class AnnouncementAdmin(ModelView, model=Announcement):
    name = "公告"
    name_plural = "公告管理"
    column_list = [Announcement.id, Announcement.title, Announcement.publisher_id, Announcement.created_time]
    column_labels = {
        Announcement.id: "公告ID",
        Announcement.title: "标题",
        Announcement.publisher_id: "发布者ID",
        Announcement.created_time: "发布时间"
    }
    column_searchable_list = [Announcement.title, Announcement.content]
    column_sortable_list = [Announcement.id, Announcement.created_time]
    icon = "fa-solid fa-bullhorn"

class FavoriteAdmin(ModelView, model=Favorite):
    name = "收藏"
    name_plural = "收藏记录"
    column_list = [Favorite.id, Favorite.user_id, Favorite.video_id, Favorite.created_time]
    column_labels = {
        Favorite.id: "记录ID",
        Favorite.user_id: "用户ID",
        Favorite.video_id: "视频ID",
        Favorite.created_time: "收藏时间"
    }
    icon = "fa-solid fa-heart"
