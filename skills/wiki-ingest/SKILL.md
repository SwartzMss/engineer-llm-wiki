---
name: wiki-ingest
description: 通过可用 Source Adapter，对一个或多个固定版本来源应用最小有用 Knowledge Profile 集合，构建或扩展有来源依据的工程 Wiki。
---

# wiki-ingest

## 目标

针对用户声明的目标，使用当前环境实际支持的来源和 Knowledge Profile，生成可持续维护且有证据支撑的工程知识。

Ingest 由 Source 和 Profile 驱动，不以仓库为唯一中心：

- **Source** 是被检查的逻辑来源，可以是仓库、文档集、单份资料或其他 Adapter 支持的来源。
- **Profile** 定义知识视角，按用户知识目标选择，不按来源类型或文件扩展名选择。
- **Ingest 任务** 是有界知识目标，一个任务可以使用多个来源和 Profile。默认不按来源、Profile、文件或实体逐一建任务。

当前可执行 Adapter 为 Git 与 filesystem。选定来源单元确实可被宿主读取并定位时，可应用 `code`、`spec-design`、`architecture-synthesis`，包括混合来源。普通文件遵循 docs/filesystem-source.md 的版本 / 字节校验，仍不承诺所有二进制 / 结构化格式可读。访问或抽取不受支持时报告 PARTIAL / BLOCKED，不得推断已成功覆盖。

## 规范性引用

遵循：

- `docs/architecture.md`
- `docs/source-model.md`
- `docs/knowledge-profiles.md`
- `docs/context-management.md`
- `docs/skill-contracts.md`
- `docs/question-driven-extraction.md`
- `docs/claim-evidence-model.md`
- `docs/wiki-schema.md`
- `docs/ai-review-execution.md`
- `docs/state-machine.md`
- `docs/failure-handling.md`
- `docs/language-policy.md`
- `docs/wiki-maintenance.md`

只从 `profiles/` 加载本任务选定的指导，不加载无关 Profile。

常规 Ingest 使用 `references/claim-template.md`、`references/evidence-template.md`、`references/analysis-plan-template.md`。`references/analysis-task-template.md` 可选，不默认创建 Task Record。

## 必需输入

- 有效 Source Manifest v1，包含选定 Source ID 和不可变 Revision ID。
- 用户知识目标，或明确的一般性首轮理解请求。
- 最小相关来源范围、获授权 Wiki 目标和基础版本。
- 可访问 `docs/knowledge-profiles.md` 和 `profiles/` 以选择指导；用户明确提供的 Profile ID 与目标一致时应遵循。
- 通过对应 Adapter 访问选定来源，并为来源 Evidence 创建 / 重新打开精确 Locator。
- 可用时提供已接受 Wiki 知识及匹配的 Init Discovery Snapshot。
- 通过对应 Adapter 读取适用来源指令。
- 仅在续接中断工作时提供原 Analysis Plan 和相关可选 Task Record。

写入前要求有效 Manifest v1、Page-Source Map v1，并验证已有 Evidence 均为 schema v1。空 Evidence 集合有效。必需产物缺失、格式错误、版本不受支持或不匹配均为 INVALID；停止并指出问题产物。不推断别名、修复记录或迁移其他代际。

无法确定来源身份、不可变版本、必需 Adapter 操作或获授权 Wiki 基础版本时，不开始证据抽取。仅当 Init 支持该来源时才路由到 Init，否则报告精确缺失能力。

## 步骤

### 0. 确定知识目标并选择 Profile

1. 理解用户想了解、比较、解释或保留的内容。一般性首轮 Wiki 请求根据 Profile 指导推导初始问题。
2. 确定答案需要的视角，使用 `docs/knowledge-profiles.md` 选择最小集合。
3. 按知识目标选择，不得仅因来源是 Git 仓库、文档、图片或某种扩展名而选择。
4. 常见路由：
   - 软件行为、仓库 / 模块职责、执行路径、实现事实：`code`。
   - 需求、预期行为、设计理由、约束、假设、验证意图：`spec-design`。
   - 跨设计意图、实现、测试或多个来源边界的重要比较：相关领域 Profile 加 `architecture-synthesis`。
5. `architecture-synthesis` 是附加综合视角，不是独立领域 Profile。至少需要关联两个不同来源边界或知识视角时才启用，并搭配相关领域 Profile。
6. 加载选定文档，验证 frontmatter 的 `profile_id` 与选定 ID 完全一致。在 Analysis Plan 及实际应用它的任务中记录 ID。
7. 不同知识目标之间存在实质歧义时，提出一个聚焦澄清问题；否则选取有依据的最小集合并披露。
8. 请求视角不受支持时不得静默替换 Profile。

### 1. 验证来源与 Adapter 能力

对每个选定来源：

1. 通过对应 Adapter 解析稳定 Source ID、Adapter 身份、访问状态和精确不可变 Revision ID。可变分支、标签、文件名、标题、URL 或检出路径都不是不可变版本。
2. 确认满足 `docs/source-model.md` 的必需操作：有界读取、精确定位创建 / 重开、明确限制报告。仅任务需要时检查可选搜索、结构化抽取或版本比较。
3. 只有来源身份、Adapter、不可变 Revision ID、定位语义和相关访问状态仍匹配时才复用 Init Discovery Snapshot。
4. 发现结果、文件名、目录名、标题、符号和图示标签仅作导航提示，不是行为或设计证据。
5. 通过 Adapter 读取适用来源指令。Git 与 filesystem 来源按获授权的记录路径读取适用 `AGENTS.md`；普通来源不要求存在该文件。
6. Snapshot 缺失或过期时，仅进行任务必要的定向发现并记录理由，不重建完整来源清单。
7. 来源 dirty、不匹配、不可访问或无法重开固定版本时，停止该来源的证据分析，不得把未提交变更引用为固定版本证据。

Git 和 filesystem 来源可包含多类文件，但 Adapter 不保证每种嵌入式、二进制、渲染或结构化资料可解释。只使用宿主确实可检查且 Adapter 可复现定位的单元；记录不支持单元及影响，不暗示已覆盖。

### 2. 建立一份精简 Analysis Plan

为本次 Ingest 创建一份 Analysis Plan，保存到 `wiki/_meta/changes/<change-id>/analysis-plan.md`。文件开头使用 YAML frontmatter：`schema_version: 1`、唯一稳定的 `plan_id` 和 `change_id`。Change Set 保存 `analysis_plan_ref: {plan_id, path}`，其中路径必须使用上述规范路径；将 Plan 和 `change-set.yaml` 都纳入候选 `changed_artifact_paths` / Snapshot Binding `files`。Plan 在 Ingest 执行期间可更新；候选冻结前完成任务状态、输出引用、缺口和下一步。冻结后不得再编辑该 Plan，任何修改都必须重新冻结候选并创建新的 Binding。

- 按不同知识目标划分任务，不按来源数、Profile 数、目录、文件或实体划分。
- 多个 Source ID / Revision ID 和 Profile ID 共同回答同一目标时可在一个任务中。
- 任务内区分证据视角，例如规定行为和实际实现即使被比较也保持独立 Claim。
- 只因目标独立、验收标准实质不同或范围无法管理而拆分任务。
- 需要多个字段、结构化比较或关系追踪时，推导任务级抽取约定；否则目标和验收标准即可。
- Profile 首轮问题是提示，不是强制标题或穷举清单。

每个任务记录目标、适用 Profile ID、参与 Source ID / Revision ID、相关来源范围、排除项、依赖、验收标准、状态、输出引用及下一步。

### 3. 执行有界、Profile 指导的分析

对每个任务：

1. 从适用指令、匹配 Init Snapshot、已接受知识、任务目标、选定 Profile 和必需来源输入构建最小上下文。
2. 可用时使用 Adapter 有界搜索 / 发现；读取原文前，搜索结果只作导航。
3. 读取 Profile 和任务所需的最小有用逻辑单元，如章节、需求、表格、图示、代码声明 / 实现、配置、测试及其他 Adapter 暴露结构；不假定每个 Adapter 都提供全部结构。
4. 只有当前证据表明验收需要额外来源单元时扩大范围。
5. 检查时记录精确 Locator、Source ID 和不可变 Revision ID。输出截断时补读缺失部分，不将截断输出引用为完整证据。
6. 转换视图实质影响定位或观察时，保留解析器 / 抽取器 / 渲染器来源信息与警告。
7. 区分 Profile 推理，不将 Code 假设带入规范 / 设计分析，反之亦然。
8. 多 Profile / 多来源综合先独立建立各视角 Claim 和 Evidence，再用 `architecture-synthesis` 检验任务必需关系。尽可能核验双方，否则记录缺口、矛盾或未解决端点。
9. 达到验收标准时停止，不扩展到穷举或无关工程问题。真正独立的目标建立聚焦后续任务。
10. 已完成发现写入适合 Profile 的规范页面与共享 Claim / Evidence。仅当部分完成 / 阻塞 / 中断发现或复杂任务级约定无法充分保存在 Plan 和规范输出时，创建可选 Task Record。

重要事实使用原子 Claim，不把每句话或导航提示都变成 Claim。推断需要明确推理，未知需要具体缺口。保留规范强度、适用范围、不确定性、冲突，以及设计意图、实现观察、测试结果的区别。

### 4. 持久化适合 Profile 的知识

1. 按选定 Profile 组织页面。只有 Code Profile 生效且仓库概览有用时才默认采用仓库概览。
2. 优先扩展相关已有页面；任务、证据与未来导航证明持续价值时才增加页面。
3. 不把所有 Profile 强制装入统一领域实体集合。可选概念保持可选，一次性属性保留在普通正文或任务级结构中。
4. 将重要事实拆成原子 Claim，映射到 Evidence v1：Source ID、不可变 Revision ID、Locator、证据类型、状态及 supports / contradicts / qualifies 关系。
5. 只更新实际检查页面和来源的 Map 条目，保留已接受内容、人工编辑和已有历史。
6. 同步索引与上下文链接。冻结候选前完成 Plan 运行摘要、缺口 / 下一步和实际操作事件。
7. 生成候选 Change Set，将精确 Diff / 证据包交给编排方。Ingest 不自行批准、发布或绕过必需 Lint / AI Review。

## 中断与续作

中断时把未完成任务标为 `partial` 或 `blocked`，在 Plan 记录精确下一步。只有已验证发现或续作细节无法保存在规范输出和 Plan 时才保存部分 Task Record。恢复前重新验证所有参与来源版本及 Wiki 基础 / 候选版本。

## 必需输出

- 选定 Profile ID、参与 Source ID / 不可变 Revision ID。
- 复用 Init Snapshot 引用，或带理由的精简定向发现更新。
- 一份位于 `wiki/_meta/changes/<change-id>/analysis-plan.md`、具有稳定身份并纳入 Snapshot Binding 的 Analysis Plan，包含有界知识任务、验收标准、状态、输出、缺口和下一步。
- 适合 Profile 的页面及仅在需要时的跨来源 / 跨视角综合。
- 重要事实的原子 Claim 和精确 Evidence v1。
- 实际检查页面和来源的 Map 条目。
- 更新后的索引和上下文链接。
- 完成的 Plan 运行摘要、候选 Change Set 和拟议 Wiki Diff。
- 明确披露不可访问来源、不支持结构、未检查范围、抽取警告、冲突及剩余未知项。

## 失败处理

遵循 `docs/failure-handling.md`。如实报告不可访问来源、版本不匹配、不支持操作、无法解析定位、截断读取、未解决冲突和部分范围。不得只概括 README、标题或少数来源单元就声称理解全部声明范围。

## 禁止的捷径

- 不将完整仓库、文档集或来源一次性读入一个上下文。
- 有匹配 Init Snapshot 时不重复完整发现。
- 不仅凭文件名、标题、目录结构、符号、构建依赖、注释或图示邻近推断含义。
- 不创建强制领域清单，不按每个来源 / Profile / 实体机械拆任务。
- 不从设计意图推断实现，不从实现推断设计意图，不从测试计划推断测试成功。
- 不虚构架构、行为、归属、关系、顺序或来源覆盖。
- 不向页面或证据摘录复制秘密或敏感内容。
- 不覆盖人工内容或自行批准候选。
