# 修复计划

## 1. 修复代码残留错误 (ReferenceError)
- **问题**：报错显示 `videoRef is not defined`，说明在将 `<video>` 标签迁移到 `ReactPlayer` 时，代码中仍保留了对旧 `videoRef` 的引用。
- **行动**：我会扫描 `VideoPlayer.tsx`，将所有剩余的 `videoRef` 引用移除或替换为 `playerRef` 的对应方法（如 `playerRef.current.getCurrentTime()`）。

## 2. 修复播放器方法调用错误 (TypeError)
- **问题**：报错 `playerRef.current?.getCurrentTime is not a function`。
- **原因**：这通常是因为 `ReactPlayer` 的 Ref 在组件初始化或服务端渲染（SSR）阶段尚未准备好，或者 TypeScript 类型定义不匹配。
- **行动**：
    - 确保只在客户端（Client-side）且 Ref 已挂载后调用 `getCurrentTime`。
    - 检查 `ReactPlayer` 的导入方式，确保正确获取组件实例。

## 3. 解决属性警告 (Unknown event handler)
- **问题**：`Unknown event handler property onDuration`。
- **行动**：这是 React 的警告，虽然不影响运行，但说明属性传递可能存在冗余。我会清理传递给 `ReactPlayer` 的属性。

## 4. 解决视频无法播放的核心问题
- **问题**：`The element has no supported sources`。
- **行动**：
    - 现在的 `ReactPlayer` 配置已经包含了 `crossOrigin` 和 `referrerPolicy`，如果仍不能播放，可能是视频源本身的编码问题或 URL 问题。
    - 我将为播放器添加 `onError` 回调，打印具体的加载错误信息到控制台，以便排查是 403 Forbidden 还是 404 Not Found。
    - 尝试启用 `ReactPlayer` 的 `controls`（原生控件）作为调试对照。

请确认执行此计划。