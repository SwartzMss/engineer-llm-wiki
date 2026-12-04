# 当前设计原则

本文概括首版的有效设计选择及理由。操作步骤以各 Skill 为准，字段和状态细节以对应规范为准。

## 1. 以 Skill / Prompt 执行工作流

通过宿主 Agent 的文件、Git、Shell 等能力完成初始化、入库、查询、更新和检查，便于在不同宿主中使用。当前不要求自建服务、编排框架、数据库或 AST 解析器。

参见 [架构](architecture.md) 和 [Skill 契约](skill-contracts.md)。

## 2. 分离知识管理、来源访问与理解视角

- Wiki Core 管理页面、Claim、Evidence、来源清单、依赖映射和知识生命周期。
- Source Adapter 负责来源身份、不可变版本、读取、定位及可用的变更检测能力。
- Knowledge Profile 根据工程问题决定理解哪些内容，以及如何解释证据。

当前可执行 Adapter 为 Git 与 filesystem；普通文件 / 目录无需 Git，来源版本通过文件清单 SHA-256 标识。Profile 包括 `code`、`spec-design` 和 `architecture-synthesis`，按问题选择。跨视角综合需要分别建立各侧证据，避免将设计意图等同于实现事实。文件可读性和定位能力由实际执行环境确认。

参见 [来源模型](source-model.md) 和 [知识分析视角](knowledge-profiles.md)。

## 3. 以问题和证据决定知识结构

采用精简的 Page、Claim、Evidence 和 Page-Source Map。模块、接口、流程、关系、图示等概念仅在实际问题与复用价值需要时创建。完整性依据声明的任务范围和验收标准判断。

每条重要事实关联精确来源版本和 Locator；推断、未知、冲突与过期状态必须明确。统一使用 Manifest v1、Evidence v1 和 Page-Source Map v1，不匹配的记录停止处理并报告问题。

参见 [页面规范](wiki-schema.md) 和 [结论与证据模型](claim-evidence-model.md)。

## 4. 独立维护知识，按影响范围更新

生成的 Wiki 位于独立、授权的 Git 工作区；原始来源保持权威性。通过 Page-Source Map 定位来源变化影响的结论和页面，重新核验后提出候选更新。影响范围无法确认时，应扩大检查并披露限制。

保留人工编辑、来源版本、已发布知识与审计记录，支持追溯和纠错。语义冲突需要明确处理，不能由生成结果覆盖。

参见 [Wiki 维护](wiki-maintenance.md) 和 [更新流程](../skills/wiki-update/SKILL.md)。

## 5. 查询默认只读，知识沉淀走更新流程

Query 优先使用已接受并发布的知识，必要时有界检查固定版本来源。保存结论需要明确请求，随后由 Update 创建候选并执行相同质量门禁。操作日志不证明知识正确或已经发布。

参见 [查询流程](../skills/wiki-query/SKILL.md)。

## 6. 分离事实状态、质量检查、批准与发布

Claim、Evidence、Page、Change Set、Review、Human Decision 和 Publication 各自记录状态。事实有依据不等于变更获批，批准不等于已经发布。

`wiki-lint` 先执行结构与溯源检查，再在同一次调用中进行同上下文 AI Review。必须披露自查性质，不能声称独立验证。人工批准绑定精确候选，发布还需明确授权。必需检查未完成时不能报告 PASS。

参见 [状态机](state-machine.md) 和 [质量门禁](quality-gate.md)。

## 7. 精确绑定候选，保证发布可恢复

审核与批准绑定候选内容、来源版本及报告。任何实质性变化都需要重新验证。发布使用精确计划和持久化回执，只完成获授权的转换；重试验证实际 Git 状态，避免重复操作。Query 依据匹配的已完成回执判断可见性。

参见 [快照绑定](snapshot-binding.md) 和 [发布恢复](publication-recovery.md)。

## 8. 按需保存执行记录

Ingest 的 Analysis Plan 承担任务登记、运行摘要与续作记录；复杂或未完成任务按需保存详细记录。部分失败要明确范围，独立且安全的任务可继续。报告只陈述实际执行、结果与限制。

参见 [上下文管理](context-management.md) 和 [失败处理](failure-handling.md)。
