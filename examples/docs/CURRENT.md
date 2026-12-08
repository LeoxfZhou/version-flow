# 当前系统基线

## 系统概述
轻量本地待办清单 Web 应用，面向单用户浏览器端日常任务管理，数据持久化在浏览器 `localStorage`，无后端服务依赖。

## 核心功能清单
- 待办项基础管理：新增、勾选完成、删除待办项（`src/todoStore.js`）
- 标签管理与筛选：为待办项绑定 1–3 个标签，支持按单个标签快速筛选列表（`src/tagFilter.js`）
- 列表展示与空态提示：展示当前筛选结果、未匹配空态和输入校验提示（`src/app.js`）

## 模块与数据流架构
```mermaid
flowchart LR
    UI[页面交互 src/app.js] --> Filter[标签筛选 src/tagFilter.js]
    UI --> Store[状态管理 src/todoStore.js]
    Filter --> Store
    Store <--> LS[(localStorage)]
```

## 关键约束与运行/验证方式
- 运行环境：纯前端静态资源，本地通过 `python3 -m http.server 8080` 启动预览。
- 数据存储：仅依赖浏览器 `localStorage`（键名 `todo_items_v1`），无云端同步。
- 验证方式：运行单元测试与浏览器手动回归验证，确保旧数据自动补齐 `tags: []`。

## 版本演进记录
| 版本 | 已落地变化 | 验收证据 |
| --- | --- | --- |
| v1-tag-filter | 新增待办标签绑定与单标签筛选，兼容历史无标签数据 | `prd` / `plan` / `closeout` 门禁通过；本地浏览器实测正常与异常场景通过 |
