# 变更日志

## Unreleased — 极简 Raw-first 架构

- 将 Engineer LLM Wiki 收敛为 Raw Sources、Markdown Wiki 和 Agent Skills 三部分。
- 移除强制 Knowledge Profile 和固定领域实体分类；由 Agent 自主决定分析路径、知识页面和目录结构。
- 将 Page 作为主要知识载体，Evidence 就近写在页面中；不再要求独立 Claim / Evidence 文件或 Page-Source Map。
- 增加统一 Raw Source 访问约定：Git / filesystem Adapter、不可变 Revision、精确 Locator 和只读边界。
- 将查询入口明确拆分：`wiki-query` 严格只读 Wiki Markdown；新增 `wiki-deepquery`，先读取 Wiki 再定向调查 Raw。两者共享知识模型且均不修改来源或 Wiki。
- 简化 Ingest、Update 和 Lint，使用候选 Diff、独立 AI Review 和人工批准承担必要治理。
- 明确不提供旧版预发布 Wiki 元数据的读取兼容或迁移；新架构是唯一知识格式。

本次改造属于首版发布前的架构收敛。旧版预发布输出不属于兼容范围，也不提供自动迁移。详见 [README](README.md)。
