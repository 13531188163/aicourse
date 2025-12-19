# 项目概述
这是一个基于 Python FastAPI 的后端项目，适配 Vue3/Next.js 前端的弹幕视频网站。支持用户登录与鉴权，后端接口支持所有功能。

# 技术栈
- **后端**: FastAPI + SQLAlchemy + MySQL
- **Python 版本**: 3.9+
- **数据库**: MySQL 8.0+

# 功能支持情况

## 1. 用户管理
- 注册/登录 (JWT 鉴权)
- 个人信息修改
- 收藏管理

## 2. 视频管理
- **上传视频**：支持上传视频文件，自动记录 `uploader_id`。
- **视频列表**：支持分页、排序、分类筛选。
- **我的视频**：`GET /api/video/my-videos` 接口，支持用户管理自己的作品。
- **视频点赞**：支持点赞逻辑，并触发通知。

## 3. 互动模块
- **弹幕**：支持弹幕发送、获取、删除。
- **评论**：支持评论发表、回复、删除、点赞。
- **通知系统**：
    - 新增 `Notification` 模型。
    - 支持点赞、回复、系统公告类型的通知生成。
    - 提供通知列表获取和标记已读接口。

## 4. 数据库架构
- **users**: 用户表
- **videos**: 视频表 (含 `uploader_id`)
- **danmus**: 弹幕表
- **comments**: 评论表
- **notifications**: 通知表 (新增)
- **announcements**: 公告表

# 运行指南

```bash
# 启动后端服务 (热重载)
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

# 开发规范
- **接口鉴权**: 需登录接口在 Header 中携带 `Authorization: Bearer <token>`。
- **数据一致性**: 所有的点赞/播放计数操作需使用原子更新或立即刷新 Session。
