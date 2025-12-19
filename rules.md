# 项目规则与规范

## 数据库规范

1. **表命名**: 使用小写下划线命名法，复数形式（如 `users`, `videos`）。
2. **主键**: 使用字符串类型的 `UUID` 作为主键，字段名为 `[table_name_singular]_id`（如 `user_id`）。
3. **时间字段**: 所有表必须包含 `created_time` (DATETIME)，可选 `updated_time`。
4. **字符集**: utf8mb4_unicode_ci。
5. **软删除**: 暂不强制要求，物理删除即可。

## API 规范

1. **RESTful**: 遵循 RESTful 风格设计。
2. **响应格式**: 统一使用 JSON，包含 `success`, `data`, `message` 字段。
3. **认证**: 使用 Bearer Token 机制，Token 放在 Authorization 头中。
4. **错误处理**: 使用 HTTP 状态码表示错误类型（400 参数错误, 401 未认证, 403 无权限, 404 不存在, 500 服务器错误）。

## 代码规范 (Python/FastAPI)

1. **结构**: 分层架构 (API -> CRUD -> Models -> Database)。
2. **类型提示**: 强制使用 Python 类型提示 (Type Hints)。
3. **异步**: 优先使用 `async/await`。
4. **依赖注入**: 使用 FastAPI 的 `Depends` 进行依赖注入。

## 代码规范 (Vue/React)

1. **组件化**: 拆分功能模块为独立组件。
2. **Hooks**: 逻辑复用使用 Custom Hooks。
3. **样式**: 使用 Tailwind CSS 进行样式开发。
4. **图标**: 使用 Lucide React 图标库。

## 新增模块规范 (Notification)

1. **通知触发**:
   - 视频被点赞 -> `type: like_video`
   - 评论被点赞 -> `type: like_comment`
   - 评论被回复 -> `type: reply`
   - 系统公告 -> `type: system` (由管理员发布)
2. **通知聚合**: 暂不聚合，每条点赞生成一条通知（后续可优化）。
3. **实时性**: 前端轮询或 WebSocket（当前阶段优先轮询实现）。
