# 变更日志

## Unreleased — 极简 Raw-first 架构

- 将 Engineer LLM Wiki 收敛为 Raw Sources、Markdown Wiki 和 Agent Skills 三部分。
- 移除强制 Knowledge Profile 和固定领域实体分类；由 Agent 自主决定分析路径、知识页面和目录结构。
- 将 Page 作为主要知识载体，Evidence 就近写在页面中；不再要求独立 Claim / Evidence 文件或 Page-Source Map。
- 增加统一 Raw Source 访问约定：Git / filesystem Adapter、不可变 Revision、精确 Locator 和只读边界。
- Query 先使用 Wiki，证据不足或需要最新实现时按需调查 Raw；不再区分强制 Standard / Deep 模式。
- 简化 Ingest、Update 和 Lint，使用候选 Diff、独立 AI Review 和人工批准承担必要治理。
- 保留旧工作区读取兼容：不自动删除或迁移既有 `_meta` 记录；新内容优先采用页面内 Evidence。

本次改造属于首版发布前的架构收敛，不承诺自动迁移旧 Wiki。详见 [README](README.md)。
