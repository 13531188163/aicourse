# 修复文件报错计划

根据用户反馈，以下三个文件存在报错，我将逐一进行分析和修复。

## 1. `/aiweb/app/admin/page.tsx`
- **问题分析**：在之前的修改中，我为 `<Button>` 组件添加了 `variant="destructive"` 和 `variant="outline"` 属性，以及引入了 Lucide 图标。需要确认 `Button` 组件是否支持这些 `variant`，如果不支持，需要更新 `Button` 组件或调整属性。另外，可能存在未使用的导入或类型错误。
- **行动**：
    - 检查 `Button` 组件定义，确保支持 `variant` 属性（如果不支持，我会更新 Button 组件）。
    - 确保所有 Lucide 图标都已正确安装和导入。

## 2. `/aiweb/components/video/VideoPlayer.tsx`
- **问题分析**：该文件之前已经修复过 `react-player` 的相关问题，但可能仍存在 `videoRef` 残留引用（虽然上次已清理，需再次确认）或者 `DanmuInstance` 类中的 Canvas 类型兼容性问题。
- **行动**：
    - 仔细检查 `DanmuInstance` 和 `VideoPlayer` 中的 TypeScript 类型定义。
    - 确保 `playerRef` 的引用安全。

## 3. `/aiweb/app/video/[id]/page.tsx`
- **问题分析**：之前的报错是 `FavoriteButton` 的导入路径问题，我已经修复了 `export default`。现在的潜在问题可能是 `params` 的处理方式。在 Next.js 15+ 中，`params` 是一个 Promise，必须 `await`。代码中已经处理了 `await params`，但我会再次检查确保没有语法错误。
- **行动**：
    - 确认 `params` 的异步解构逻辑正确。
    - 检查 `FavoriteButton` 的引用是否已生效。

## 4. 补充：更新 UI 组件
- 为了支持 Admin 页面的美观，我可能需要更新 `Button` 和 `Input` 组件的样式定义，使其支持 `variant` 属性。

请确认执行修复。