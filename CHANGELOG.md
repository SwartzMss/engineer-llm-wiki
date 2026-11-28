# 变更日志

## Unreleased

- 修复部分页面替换时整批 Change Set 被提前 supersede 的查询可见性问题；未被替代的页面保留原发布归属与回执。
- 发布计划与收尾同步 Page-Source Map 的页面状态，限制为精确字段变更，并检查发布后状态一致性。
- 统一 Git 行范围 locator 为整数 `start_line` / `end_line`，明确范围和失败边界；区分 Update 中 Map 文件缺失与覆盖不完整的处理路径，并补充手工回归场景。

- 统一 Init 入口为 `wiki-init`，移除旧 `code-wiki-*` 兼容 Skill；五个日常工作流统一使用 `wiki-*` 命名。
- 校正文档、模板和验收测试中的 Code-only / Repository-first 遗留表述；Code 专属页面组织保留在 Code Profile 内。
- 将 Git Adapter 证据规范明确为适用于所有 Knowledge Profiles；同一 Git Source 可分别承载实现、规范和设计资料。
- 修正 Quality Gate 的报告要求：Ingest 以 Analysis Plan 作为唯一任务登记、运行摘要和续作记录，不再要求独立 Ingestion Report。
- 将恢复测试夹具中的 Process 专属页面路径改为普通知识页面路径，并同步调整测试 ID / 索引引用。
- 保留历史 ADR 与 Changelog，不删除设计历史；为已被取代的 ADR 明确标注状态。未增加 Adapter、解析器、Schema 或运行时功能。

- 统一 Source Model 存储契约为 Manifest v4 / Evidence v2 / Page-Source Map v2，移除尚未投入使用的 V3 兼容、双模式读写和 V3 → V4 迁移流程；不支持或不匹配的 Schema 统一报 INVALID。保留 schema_version 标识及不可变 Source Revision 追溯。

- 将 AI Review 合并为 `code-wiki-lint` 内部的默认第二阶段：确定性 Lint PASS 后自动执行同上下文语义复核；统一输出一份包含两个阶段结果的 Lint Report。删除独立 `code-wiki-review` Skill、AI Review Task Template 和独立 Review Report Template；保留内部 AI Review Checklist、审核决策状态，以及人工批准和显式发布边界。

- 将当前产品范围通用化，面向任意软件代码仓库：不限定编程语言、框架、操作系统、平台、部署拓扑或仓库数量，也不要求预先建立 Process 分类或完整的 System Wiki。多仓库、Git Submodule 和配置变体仅在实际分析范围需要时启用；此前的领域专用 ADR 仅作为历史记录保留。

- 将当前质量流程统一为同上下文 AI Review；移除对隔离 Subagent Review、全新 Reviewer 上下文和第二个对话的强制要求。人工批准与显式发布授权仍然相互独立。
- 将 Review 执行契约和任务模板统一调整为 AI Review 术语，并同步 Skills、质量门禁、升级策略、报告模板和 Wiki 内部说明。
- 保留强制的 Snapshot Binding；优先使用基于 Commit 的候选快照，并继续将基于 Patch 的恢复方式作为后备方案。
- 强化合成恢复验证：为 Case B 使用独立目标，并通过自动化检查确保损坏的绑定会被拒绝，且不会修改其 Registry 或目标内容。
- 明确发布恢复属于文件/Git 重试契约，不需要运行时或额外服务。

- 删除过时的合成示例，包括已废弃的 Code Analysis Snapshot；将恢复验证文档移动到 `tests/`，与其 Fixture 生成器放在一起。

- 将有边界的源码调查整合进 Ingest 和 Query；删除独立的 Code Analysis Skill、模型/Provider 契约以及专用 Snapshot/Report 产物。保留可选的 Module、Component、Relation 和 Diagram 知识，并通过常规 Claim/Evidence 和 Page-Source Map 记录发现。
- 精简 Ingest 产物：Analysis Plan 成为唯一的任务登记表；已完成的发现记录在 Process 页面和 Claim/Evidence 中；仅对部分完成或复杂任务按需保留详细 Task Record。任务执行和覆盖情况统一使用一套状态。
- 将按 Process 统计的覆盖清单，以及选定范围/Manifest 全范围的结果合并到 Lint Report 的 LINT-015 部分；删除独立的 Process Coverage Report 模板。
- 将 Ingest 运行摘要、知识缺口和后续操作合并到 Analysis Plan；删除独立的 Ingestion Report 模板及其 Change Set 引用。
- 删除 Ingest Session ID、Checkpoint、Context Pack、Handoff Note 和 Session 恢复协议；Analysis Plan 成为常规情况下唯一的续作记录，未完成或复杂任务可选用 Task Record。
- 删除 Tree-sitter 提取器、离线 Wheelhouse、安装器、Parser 专用 Schema/产物、CI Workflow 和相关测试。内置 Code Analysis 仅使用有边界的源码检查；外部分析器保留为未来可选扩展。
- 保留发布进度 Checkpoint，因为它们用于保障 Git 发布的幂等性，而不是管理模型上下文生命周期。
- 曾将 Ingest 重构为 Process 驱动的首轮分析：复用与源码版本绑定的 Init Discovery Snapshot，默认每个 Process 建立一个基线任务，并按需启用深入 Code Analysis。
- 将 Wiki Schema 重构为最小核心知识层、可选的问题驱动扩展，以及独立的溯源/工作流记录。
- 增加 Task-Specific Extraction Contract，使 Ingest 只提取具体工程问题所需的字段和关系；同时明确可复用 Schema Extension 的晋升条件。
- 将 Process、Module、Interface、Workflow、System 和 Platform Profile 模板调整为轻量提纲，而不是要求逐项填满字段的检查清单。
- 在适用场景下将 Claim / Evidence 和 Page-Source Map 字段设为条件项；继续严格要求源码身份、Claim-Evidence 可追溯性、Source Manifest v2、LINT-015 和审批门禁。
- 当已批准的 Wiki 知识不足且能够访问固定版本源码时，允许 Query 执行有边界的只读源码检查。

- 在原有 Process-centric 模型下增加仓库级 Module、Code Component、Code Relation 和 Diagram 知识，但不改变 Process 作为系统知识主要实体的定位。
- 增加 Skill-first Code Analysis 工作流，用于生成仓库级 Module、Component、Relation 和有证据支撑的 Diagram 知识。内置方法采用有边界的源码检查；外部分析器仍作为独立的未来可选扩展。

- 明确首次使用生命周期：Init 负责初始化清单，Ingest 负责实质性源码分析和 Process Wiki 生成；只有需要跨 Process 的 System 综合分析时才执行 Integrate。
- 定义版本化 Snapshot Binding Bundle、可移植 Registry 引用、完整性/重建检查，以及独立的门禁验证与归档；Change Set、Review 和 Human Decision 绑定到同一记录摘要。
- 定义发布计划和持久化的进度/授权记录，包含预写 Commit 标识、目标更新校验、幂等重试，以及新发布内容必须通过 Receipt 才能对外可见。
- 在 Ingest、Integrate 和 Update 的直接及嵌套调用中，明确在质量门禁步骤前执行 candidate-only / no-Review 边界检查。
- 增加可复现的合成恢复 Fixture，并记录全新上下文、Patch 修改、中断/重试、可见性和内容保留等验证结果。
- 在目标 Wiki 中增加 AGENTS.md 入口，提供可移植的 Package 来源信息和自包含的只读 Query 指引；同时保留现有人工编写的说明。
- 定义同步的索引摘要、基于状态的导航、上下文交叉链接和只追加的操作事件；不修改已冻结的 Review Snapshot。
- 增加显式的 Query → Update 知识沉淀流程，使用原始证据并遵循现有质量/发布门禁，即使源码版本没有变化也适用；普通 Query 仍保持只读，Query 日志默认关闭。
- 扩展 Init、Ingest、Integrate、Query、Update、Lint 和 Review 的契约与模板，以支持知识维护闭环。
- 明确用户显式要求的阶段边界，以及未提交候选内容的精确外部绑定；冻结的报告和发布元数据与已审核知识分开保存。

- 曾将 Ingest 重构为仓库发现、有限范围的 Analysis Task、定向源码阅读，以及规范化的 Process / Claim / Evidence 产物。
- 增加有边界的源码阅读规则和可复用的 Analysis Task 模板，不引入运行时、数据库、AST 提取器或 Token 计数服务。
- 调整 Process Integration，优先消费持久化的任务结果；仅在定向验证或跨边界问题尚未解决时重新读取源码。
- 定义可选的宿主原生 Subagent 委派机制，用于执行相互独立的 Ingest 任务，同时保留原先强制隔离的 Review 门禁设计。

## v0.1.0

- 建立以 Process 为中心、支持多仓库的 Code LLM Wiki。
- 将 QNX、Android 和 Linux-TBOX 定义为第一阶段的 Platform Profile。
- 将部署上下文绑定到 Platform Profile，而不是建立不受限制的操作系统/产品矩阵。
- 定义独立的 System 级和 Process 级知识，以及 Repository ↔ Process 多对多映射。
- 增加显式的 Process-to-Profile 适用性记录。
- 增加原子化 Claim-Evidence 映射和 Page-Source Map，用于源码溯源与增量影响分析。
- 定义相互独立的 Claim、Evidence、Page、Change Set、Review、Human Decision 和 Publication 状态域。
- 定义 Lint → 自动委派的独立 Review Subagent → Human Review → 显式授权 Publication 质量门禁。
- 将人工批准绑定到精确的候选 Diff / Wiki Revision 及相关 Source Manifest / 源码版本，并定义审批失效规则。
- 定义宿主原生 Subagent 自动委派、全新上下文隔离、只读 Review、绑定 Snapshot 的报告，以及无法委派时的阻断行为；不提供人工 Reviewer 交接或同上下文回退方式。
- 定义针对仓库部分失败、Commit 不匹配、源码不可访问、证据冲突、Review 失败、人工编辑、过期 Claim 和敏感数据的异常处理机制。
- 增加 Change Set、Init、Ingestion、Integration、Update、Lint、Independent Review、Independent Review Subagent Task、Human Review Summary、Human Decision、Repository、Claim、Evidence、Page-Source Map、Interface、Workflow、Platform Profile 和 Architecture Decision 模板。
- 将可选的 CMake Graphviz DOT 纳入构建依赖证据；暂不引入 AST 提取。
- 提供无需自定义 TypeScript Runtime 的可移植 Skill / Prompt 工作流。
- 规定 Skill 指令使用英文，生成的 Wiki / 报告默认使用简体中文，并保留源码标识符和机器可读元数据。
- Phase 0 暂不要求使用真实业务仓库完成端到端 POC。
