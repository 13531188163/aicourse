# API 接口文档

此文档定义了弹幕视频分享网站后端提供的所有 API 接口。

## 通用说明

- 所有接口都返回 JSON 格式数据
- 成功响应格式：`{"success": true, "data": {...}}`
- 错误响应格式：`{"success": false, "message": "错误信息", "error_code": "错误代码"}`
- Content-Type: application/json
- 请求头必须包含 Authorization 字段（除了注册/登录接口）

## 用户认证模块

### 注册
- **路径**: `POST /api/register`
- **功能**: 用户注册
- **请求体**:
  ```json
  {
    "username": "用户名(必填)",
    "password": "密码(6-20字符，不含特殊字符)"
  }
  ```
- **响应**:
  ```json
  {
    "success": true,
    "data": {
      "user_id": "用户ID",
      "username": "用户名",
      "login_token": "登录凭证"
    }
  }
  ```

### 登录
- **路径**: `POST /api/login`
- **功能**: 用户登录
- **请求体**:
  ```json
  {
    "username": "用户名(必填)",
    "password": "密码(必填)"
  }
  ```
- **响应**:
  ```json
  {
    "success": true,
    "data": {
      "user_id": "用户ID",
      "username": "用户名",
      "login_token": "登录凭证"
    }
  }
  ```

### 检查登录状态
- **路径**: `GET /api/check-login`
- **功能**: 检查登录凭证的有效性
- **请求头**:
  ```
  Authorization: Bearer [登录凭证]
  ```
- **响应**:
  ```json
  {
    "success": true,
    "data": {
      "user_id": "用户ID",
      "username": "用户名"
    }
  }
  ```

### 登出
- **路径**: `POST /api/logout`
- **功能**: 注销登录，使登录凭证失效
- **请求头**:
  ```
  Authorization: Bearer [登录凭证]
  ```
- **响应**:
  ```json
  {
    "success": true
  }
  ```

## 视频模块

### 获取视频列表
- **路径**: `GET /api/videos`
- **功能**: 获取视频列表，支持分页、筛选和排序
- **查询参数**:
  - `page`: 页码，默认为 1
  - `size`: 每页大小，默认为 10
  - `category`: 视频分类
  - `keywords`: 搜索关键词
  - `sort_by`: 排序方式 (hot, time)，默认为 hot
- **响应**:
  ```json
  {
    "success": true,
    "data": {
      "total": 100,
      "page": 1,
      "size": 10,
      "videos": [
        {
          "video_id": "视频ID",
          "title": "视频标题",
          "description": "视频描述",
          "cover_url": "封面图URL",
          "video_url": "视频URL",
          "duration": "视频时长(秒)",
          "view_count": "播放次数",
          "like_count": "点赞数",
          "category": "分类",
          "uploader_id": "上传者ID",
          "created_time": "创建时间"
        }
      ]
    }
  }
  ```

### 获取视频详情
- **路径**: `GET /api/videos/{video_id}`
- **功能**: 获取单个视频的详细信息
- **路径参数**:
  - `video_id`: 视频ID
- **响应**:
  ```json
  {
    "success": true,
    "data": {
      "video_id": "视频ID",
      "title": "视频标题",
      "description": "视频描述",
      "cover_url": "封面图URL",
      "video_url": "视频URL",
      "duration": "视频时长(秒)",
      "view_count": "播放次数",
      "like_count": "点赞数",
      "category": "分类",
      "uploader_id": "上传者ID",
      "created_time": "创建时间"
    }
  }
  ```

### 点赞/取消点赞视频
- **路径**: `POST /api/videos/{video_id}/like`
- **功能**: 对视频进行点赞或取消点赞
- **请求头**:
  ```
  Authorization: Bearer [登录凭证]
  ```
- **路径参数**:
  - `video_id`: 视频ID
- **请求体**:
  ```json
  {
    "action": "like/dislike"
  }
  ```
- **响应**:
  ```json
  {
    "success": true,
    "data": {
      "like_count": "更新后的点赞数"
    }
  }
  ```

## 视频管理模块

### 视频上传
- **路径**: `POST /api/video/upload`
- **功能**: 上传视频
- **请求头**:
  ```
  Authorization: Bearer [登录凭证]
  Content-Type: multipart/form-data
  ```
- **请求体**:
  ```json
  {
    "video_url": "视频URL",
    "cover_url": "封面图URL",
    "title": "视频标题",
    "description": "视频描述",
    "category": "视频分类"
  }
  ```
- **响应**:
  ```json
  {
    "success": true,
    "data": {
      "video_id": "视频ID",
      "created_time": "创建时间",
      "uploader_id": "上传者ID"
    }
  }
  ```

### 视频信息编辑
- **路径**: `PUT /api/video/edit/{video_id}`
- **功能**: 编辑视频信息
- **请求头**:
  ```
  Authorization: Bearer [登录凭证]
  ```
- **路径参数**:
  - `video_id`: 视频ID
- **请求体**:
  ```json
  {
    "title": "新标题(可选)",
    "description": "新描述(可选)",
    "cover_url": "新封面图URL(可选)",
    "video_url": "新视频URL(可选)",
    "category": "新分类(可选)"
  }
  ```
- **响应**:
  ```json
  {
    "success": true,
    "data": {
      "video_id": "视频ID",
      "updated_time": "更新时间"
    }
  }
  ```

### 视频删除
- **路径**: `DELETE /api/video/delete/{video_id}`
- **功能**: 删除视频及其关联数据
- **请求头**:
  ```
  Authorization: Bearer [登录凭证]
  ```
- **路径参数**:
  - `video_id`: 视频ID
- **响应**:
  ```json
  {
    "success": true
  }
  ```

### 我的视频管理
- **路径**: `GET /api/video/my-videos`
- **功能**: 获取我的视频列表，支持分页、筛选和排序
- **请求头**:
  ```
  Authorization: Bearer [登录凭证]
  ```
- **查询参数**:
  - `page`: 页码，默认为 1
  - `size`: 每页大小，默认为 10 (最大100)
  - `category`: 视频分类
  - `keywords`: 搜索关键词
  - `sort_by`: 排序方式 (hot, time)，默认为 hot
- **响应**:
  ```json
  {
    "success": true,
    "data": {
      "total": 100,
      "page": 1,
      "size": 10,
      "videos": [
        {
          "video_id": "视频ID",
          "title": "视频标题",
          "description": "视频描述",
          "cover_url": "封面图URL",
          "video_url": "视频URL",
          "duration": "视频时长(秒)",
          "view_count": "播放次数",
          "like_count": "点赞数",
          "category": "分类",
          "uploader_id": "上传者ID",
          "created_time": "创建时间"
        }
      ]
    }
  }
  ```

## 弹幕模块

### 按时间点获取弹幕
- **路径**: `GET /api/danmus/{video_id}`
- **功能**: 获取指定视频在特定时间段内的弹幕列表
- **路径参数**:
  - `video_id`: 视频ID
- **查询参数**:
  - `start_time`: 开始时间点(秒)
  - `end_time`: 结束时间点(秒)
- **响应**:
  ```json
  {
    "success": true,
    "data": {
      "danmus": [
        {
          "danmu_id": "弹幕ID",
          "content": "弹幕内容",
          "color": "弹幕颜色(十六进制)",
          "position": "弹幕位置(top/middle/bottom)",
          "time": "发送时间点(秒)",
          "user_id": "发送者ID",
          "username": "发送者名称",
          "created_time": "创建时间"
        }
      ]
    }
  }
  ```

### 发送弹幕
- **路径**: `POST /api/danmus`
- **功能**: 发送弹幕到指定视频
- **请求头**:
  ```
  Authorization: Bearer [登录凭证]
  ```
- **请求体**:
  ```json
  {
    "video_id": "视频ID",
    "content": "弹幕内容",
    "color": "弹幕颜色(十六进制)",
    "position": "弹幕类型(scroll/top/bottom)",
    "time": "视频时间点(秒)"
  }
  ```
- **响应**:
  ```json
  {
    "success": true,
    "data": {
      "danmu_id": "弹幕ID",
      "created_time": "创建时间"
    }
  }
  ```

### 删除弹幕
- **路径**: `DELETE /api/danmus/{danmu_id}`
- **功能**: 删除指定弹幕（仅限自己的弹幕）
- **请求头**:
  ```
  Authorization: Bearer [登录凭证]
  ```
- **路径参数**:
  - `danmu_id`: 弹幕ID
- **响应**:
  ```json
  {
    "success": true
  }
  ```

## 评论模块

### 获取视频评论列表
- **路径**: `GET /api/comments/{video_id}`
- **功能**: 获取指定视频的评论列表
- **路径参数**:
  - `video_id`: 视频ID
- **查询参数**:
  - `page`: 页码，默认为 1
  - `size`: 每页大小，默认为 10
  - `parent_id`: 父评论ID，用于获取某个评论下的回复
- **响应**:
  ```json
  {
    "success": true,
    "data": {
      "total": 100,
      "page": 1,
      "size": 10,
      "comments": [
        {
          "comment_id": "评论ID",
          "content": "评论内容",
          "user_id": "评论者ID",
          "username": "评论者名称",
          "like_count": "点赞数",
          "parent_id": "父评论ID(如果是回复)",
          "created_time": "创建时间",
          "updated_time": "更新时间"
        }
      ]
    }
  }
  ```

### 发表评论
- **路径**: `POST /api/comments`
- **功能**: 发表对视频的评论
- **请求头**:
  ```
  Authorization: Bearer [登录凭证]
  ```
- **请求体**:
  ```json
  {
    "video_id": "视频ID",
    "content": "评论内容",
    "parent_id": "父评论ID(可选，用于回复评论)"
  }
  ```
- **响应**:
  ```json
  {
    "success": true,
    "data": {
      "comment_id": "评论ID",
      "created_time": "创建时间"
    }
  }
  ```

### 更新评论
- **路径**: `PUT /api/comments/{comment_id}`
- **功能**: 更新自己的评论
- **请求头**:
  ```
  Authorization: Bearer [登录凭证]
  ```
- **路径参数**:
  - `comment_id`: 评论ID
- **请求体**:
  ```json
  {
    "content": "新的评论内容"
  }
  ```
- **响应**:
  ```json
  {
    "success": true,
    "data": {
      "comment_id": "评论ID",
      "updated_time": "更新时间"
    }
  }
  ```

### 删除评论
- **路径**: `DELETE /api/comments/{comment_id}`
- **功能**: 删除自己的评论
- **请求头**:
  ```
  Authorization: Bearer [登录凭证]
  ```
- **路径参数**:
  - `comment_id`: 评论ID
- **响应**:
  ```json
  {
    "success": true
  }
  ```

### 点赞/取消点赞评论
- **路径**: `POST /api/comments/{comment_id}/like`
- **功能**: 对评论进行点赞或取消点赞
- **请求头**:
  ```
  Authorization: Bearer [登录凭证]
  ```
- **路径参数**:
  - `comment_id`: 评论ID
- **请求体**:
  ```json
  {
    "action": "like/dislike"
  }
  ```
- **响应**:
  ```json
  {
    "success": true,
    "data": {
      "like_count": "更新后的点赞数"
    }
  }
  ```

## 消息通知模块 (New)

### 获取消息列表
- **路径**: `GET /api/notifications`
- **功能**: 获取当前用户的消息列表，支持分页
- **请求头**:
  ```
  Authorization: Bearer [登录凭证]
  ```
- **查询参数**:
  - `page`: 页码
  - `size`: 每页大小
  - `type`: 消息类型 (system, reply, like_video, like_comment)
- **响应**:
  ```json
  {
    "success": true,
    "data": {
      "total": 100,
      "notifications": [
        {
          "id": "消息ID",
          "type": "消息类型",
          "content": "消息内容",
          "source_id": "来源ID",
          "is_read": false,
          "created_time": "创建时间"
        }
      ]
    }
  }
  ```

### 标记消息已读
- **路径**: `PUT /api/notifications/{id}/read`
- **功能**: 将指定消息标记为已读
- **请求头**:
  ```
  Authorization: Bearer [登录凭证]
  ```
- **响应**:
  ```json
  {
    "success": true
  }
  ```
