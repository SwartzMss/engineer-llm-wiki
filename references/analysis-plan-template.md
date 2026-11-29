---
schema_version: 1
plan_id: <stable-plan-id>
change_id: <change-id>
---

# 分析计划模板

**规范路径：** `wiki/_meta/changes/<change-id>/analysis-plan.md`。每个 Ingest Change Set 对应一份 Plan；路径中的 Change ID 必须与 frontmatter 一致。

每次 Ingest 使用一份精简 Analysis Plan，作为任务登记表、运行摘要及常规续作记录。

## 元数据

- 选定 Profile ID：
- Source ID / 不可变 Revision ID：

## 任务登记表

只为请求的知识目标及来源 / Profile 范围创建必要任务，不默认按来源或 Profile 逐一建任务。首轮 Ingest 通常针对知识目标建立一个任务，可覆盖多个来源和 Profile。只因目标独立、验收标准实质不同或范围过大而拆分。

| 顺序 | Task ID | Profile ID | Source ID / 不可变 Revision ID | 目标 | 来源范围 / 候选单元 | 依赖任务 | 验收标准 | 状态 | 输出引用 / 下一步 |
|---|---|---|---|---|---|---|---|---|---|

任务状态：pending / in_progress / complete / partial / blocked。

## 运行摘要

- 开始 / 完成时间：
- 已检查 / 跳过的来源：
- 定向发现更新及理由：
- 创建 / 更新的页面：
- 创建 / 更新的 Claim / Evidence：

### 缺口与下一步

| 来源 / 任务 | 缺口或阻断项 | 影响 | 下一步 |
|---|---|---|---|

### 建议下一步

保持简洁，任务计数从登记表推导。Plan 负责任务定义、状态、缺口和续作；Manifest 负责来源身份和不可变版本；规范页面与 Claim/Evidence 保存发现；Lint Report 保存确定性门禁结果。

## 规则

- 不按来源、Profile、目录、文件、函数或可选主题逐一创建任务。
- 已完成发现保存在规范页面和 Claim/Evidence 中，此处引用输出。
- 普通任务或仅因 Plan 有多任务，不创建详细 Task Record。只有复杂任务级约定或部分完成 / 阻塞 / 中断发现无法充分保存在 Plan 和规范输出时，才使用 references/analysis-task-template.md。
- 记录运行及各任务实际应用的 Profile ID，不记录考虑过但未采用的 Profile。
- Profile ID 描述运行范围，不是规范 Wiki Schema 新字段。
- Plan 不是所有领域实体或工程问题的检查清单。
- Plan 在候选冻结前可以随任务执行更新；冻结后它是候选快照的一部分，必须保持不可变。任何后续修改都产生新的候选快照和 Snapshot Binding，不得覆盖已绑定的 Plan。
