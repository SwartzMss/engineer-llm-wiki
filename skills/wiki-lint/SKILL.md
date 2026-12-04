---
name: wiki-lint
description: 对声明的来源与 Knowledge Profile 范围执行共享 Wiki 质量门禁，先做确定性结构与溯源检查，再做同上下文 AI 语义审核。
---

# wiki-lint

## 目标

通过一个入口，对 Ingest 或 Update 声明的精确来源 / Profile / 问题范围执行完整候选质量门禁。

Lint 包含两个有序内部阶段：
1. **确定性 Lint**：验证结构、Schema、溯源、证据引用、映射、链接和工作流状态。
2. **AI Review**：确定性 PASS 后，重新打开精确候选和固定来源证据，检查事实正确性、证据匹配、遗漏、范围与矛盾。

默认在同一次调用中执行两阶段，输出一份统一 Lint Report。AI Review 是当前 Agent 的同上下文自查，不是独立验证。

## 规范性引用

遵循 docs/skill-contracts.md、docs/knowledge-profiles.md、docs/ai-review-execution.md、docs/wiki-schema.md、docs/question-driven-extraction.md、docs/claim-evidence-model.md、docs/state-machine.md、docs/quality-gate.md、docs/human-escalation-policy.md、docs/failure-handling.md、docs/language-policy.md 和 docs/wiki-maintenance.md。只加载候选 Change Set 及其 Analysis Plan 指明的 Profile 指导。本 Skill 不限定 Profile。

使用：
- references/lint-report-template.md：统一报告。
- references/ai-review-checklist.md：内部 AI Review 检查清单。

依赖冻结快照数据前，按 docs/snapshot-binding.md 验证精确候选。

## 输入

- 候选 Wiki 树和基础版本。
- Source Manifest v1，包含有效 Source ID 和不可变 Revision ID。
- Claim-Evidence 记录。
- Page-Source Map。
- Change Set 和声明的来源 / Profile / 页面范围，Profile ID 来自 Ingest / Update 运行记录。
- 可用时提供 Source Adapter 或来源定位访问。
- 已冻结候选的快照绑定引用及预期摘要。

缺少必需输入时，根据属于 Schema 违规还是能力不可用，将受影响确定性检查标为 FAIL 或 PARTIAL。绑定缺失、损坏或不匹配会阻止依赖冻结候选的阶段。

## 执行

### 0. 确定范围和快照

1. 确认请求的候选、Change Set 和明确停止边界。初始 Change Set 输入只用于取得 `change_id` 和 `snapshot_binding_ref`；预期 Binding 摘要必须来自外部已授权交接记录或上游报告 / 决策，不能从冻结 Change Set 的 null 字段或重新计算值推导。在候选重建前，不读取或信任其中的 Profile ID、Task / Source 范围或 `analysis_plan_ref`。
2. 按 `docs/snapshot-binding.md` 验证 Binding、不可变 payload、完整 patch 和候选 tree OID，并在隔离位置重建精确候选。任何缺失 / 损坏 / 不匹配都将运行结果设为 BLOCKED，停止后续阶段。
3. 从重建后的 candidate tree 读取 `wiki/_meta/changes/<change-id>/change-set.yaml`，验证 `change_id` 和 Binding 引用与已验证记录一致；该 Change Set 路径必须出现在 Binding `files` 和 `changed_artifact_paths` 中，且 `files.after.sha256` 与候选文件字节一致。不得继续使用候选树外的 Change Set 副本。
4. 对 `origin: ingest`，必须从已验证 Binding 的 `analysis_plan` 定位 `wiki/_meta/changes/<change-id>/analysis-plan.md`。验证 Change Set 的 `analysis_plan_ref`、Plan frontmatter 中的 `schema_version` / `plan_id` / `change_id`、Binding 的路径 / ID / SHA-256、`changed_artifact_paths` 中的 Plan 路径，以及 Binding `files` 中该路径的 `after.sha256` 完全一致；同时确认 Plan 的 Source / Revision 对包含于 Binding 的 `source_revisions`。任一项缺失或不匹配时，记录 BLOCKED，AI Review 为 NOT_RUN，禁止从其他路径、旧报告或对话记录回退读取 Profile。
5. 只有完成上述验证后，才从 Plan 解析实际 Profile ID、Task 范围、验收标准和参与来源；确认 Change Set 影响范围与任务范围一致，再加载选定 Profile 并验证 frontmatter 的 `profile_id`。
6. 对 Update 等其他 origin，也必须在候选重建和 Change Set 验证之后读取对应运行报告；核对报告与 Change Set、Binding 的来源版本和候选范围一致。无法解析或验证时阻止门禁，不使用未绑定的历史报告或聊天记录。
7. 确认各 Profile 任务范围和验收标准，不要求非活动 Profile 的可选概念。
8. 候选和来源保持只读。本 Skill 不修复来源文件、不改变来源版本或 Adapter 元数据。

仅候选请求在本 Skill 前停止。明确要求**仅确定性 Lint**时只执行 Phase 1，AI Review 标 NOT_RUN，说明完整门禁未通过，候选不能进入人工批准或发布。

### Phase 1：确定性 Lint

执行声明范围的全部必需确定性检查。

#### 1. 来源溯源

- Source Manifest 存在并符合 schema v1。
- Source ID 唯一；每个来源有有效 Adapter 标识、合法 access_status 和唯一不可变 Revision ID。
- Revision 状态为 selected / historical / inaccessible / mismatch。Manifest 中可访问且已检查的来源至少有一个 selected 版本；不可访问或未解析来源说明无 selected 版本的原因。
- 引用的 Source ID / Revision ID 均可解析；Evidence 引用版本在 Manifest 中保留为 selected 或 historical。
- 每条 Evidence 使用 schema_version 1 和 source_id / revision_id / locator；Map 使用 schema_version 1 和 source_id / revision_id / evidence_ids。
- Evidence 来源 / 版本对存在于 Manifest；Map 引用对应相同来源 / 版本的 Evidence。
- 缺失、不支持或不匹配的 Schema 代际均为 INVALID，不迁移或推断旧别名。
- Locator 结构符合 Adapter 定义。valid Evidence 必须在精确版本解析。unverified、stale、inaccessible、conflicting Evidence 说明限制，不计为 verified Claim 的当前支持。redacted Evidence 保留安全定位和关联限制 / 报告中的脱敏理由；仅在精确来源 / 版本 / 定位实际解析并检查后才可支持 verified Claim，被省略摘录本身不是证据。
- Git 来源验证完整 SHA、检出状态及相关 submodule 固定版本。
- filesystem 来源按 docs/filesystem-source.md 验证清单 Revision、声明范围、路径安全、原始字节摘要及原生 Locator；当前选定范围检查新增 / 修改 / 删除，历史版本只接受与记录摘要一致的原始字节。结构无效 FAIL，必要来源无法重开 PARTIAL / BLOCKED，不进入 AI Review。
- 按 docs/source-model.md 验证 `git.line_range`：仓库相对路径、整数且从 1 开始的闭区间行号、固定版本范围；拒绝不支持的 `range` 别名，不猜测其含义。
- 披露 dirty、不匹配、未初始化或不可访问状态。
- 仅适用时检查 Adapter 专属发现和指令记录。
- 不复制凭据、令牌、私钥或敏感内容。

#### 2. 页面与元数据完整性

- 实质性页面按 docs/wiki-schema.md 包含稳定 ID、标题、类型、内容状态、所属 Change Set 和来源版本。
- `origin: ingest` 的 Change Set 必须引用候选快照中唯一且有效的 Analysis Plan；其身份、路径和摘要必须已通过 Snapshot Binding 验证。
- 可选实体类型仅在存在时验证。
- 不强制领域专属实体或页面类型。
- 无空占位章节或缺乏依据的实体引用。
- ID 唯一，全部声明引用可解析。

#### 3. Claim-Evidence 完整性

- 重要事实 Claim 原子化、范围明确、状态有效。
- 非 unknown 的重要 Claim 至少引用一个 Evidence。
- Evidence 标识 Source ID、不可变 Revision ID、Locator、证据类型与状态。
- 校验 Evidence 引用、关系枚举和状态组合。
- inferred Claim 展示推理和相关假设。
- unknown Claim 指出缺失证据或未解决问题。
- stale 或 contradicted Claim 不作为当前事实。

#### 4. Map 与增量更新

- 每个实质性页面有匹配 Map 条目。
- 页面 ID / 路径 / 类型 / 内容状态和 Claim ID 匹配。
- 发布在范围内时，绑定计划为各影响页面包含匹配的页面与 Map 状态转换，按唯一 page ID 选择并给出精确前后值，保留其他 Map 字段及无关条目。
- 来源引用标明精确来源 / 版本及相关 Evidence ID；dependency locator 由 Adapter 校验。
- 仅包含已知且实际检查的依赖。
- 过期 Evidence 传播到受影响 Claim 和页面。
- 批准绑定与候选 Diff、Wiki 版本、Manifest 和相关来源版本一致。

#### 5. 关系与可选实体

- 每条关系端点可解析，类型 / 方向、证据和状态明确。
- 存在的可选概念和产物须验证；除非任务验收明确要求，否则缺少可选项不构成失败。

#### 6. 链接、导航和状态

- 内部 Markdown 链接可解析。
- 索引对每个实质性页面覆盖一次，链接可解析，摘要字段存在，candidate / accepted / published 状态与声明记录一致。
- Change、Review、Human Decision、Publication 状态符合 docs/state-machine.md。
- 本地 AGENTS.md、索引、日志、包溯源和快照隔离符合 docs/wiki-maintenance.md。
- 适用时验证 Query Capture 范围和证据。

#### 7. 敏感数据

- 用明确规则扫描候选内容及摘录，记录命中和扫描范围。需要上下文解释的命中交由 AI Review。
- 脱敏证据保留定位，不保留秘密值。

#### Phase 1 结果与停止条件

- **PASS**：全部必需检查已运行并通过，在本次调用自动进入 Phase 2。
- **FAIL**：存在必需结构、Schema、溯源、证据、链接或状态违规。记录发现并停止，不对未通过确定性检查的候选做 AI Review。修正候选后重跑完整 Lint。
- **PARTIAL**：必需来源 / 校验能力不可用，或范围只部分检查。记录精确限制并停止，不声称整体 PASS。
- **NOT RUN**：必需检查未执行，解释原因并阻止继续。

### Phase 2：AI Review

Phase 1 PASS 后自动执行，不要求用户调用另一个 Skill。

#### 审核模式

- 记录 review_mode: same_context_self_review。
- 记录 same_context_as_generation: true 和 independent_verification: false。
- 使用生成 / 更新候选的同一 Agent 上下文，不声称独立验证。
- 切换到批判性审核视角，将生成者描述和结论作为待验证假设。
- 保持只读，不修复候选、不批准、发布、合并或修改 Git 状态。

#### 审核包

使用精确候选快照 / Diff、基础 commit、已验证绑定、Manifest 与不可变来源版本、Claim-Evidence 映射、Map、相关原文摘录 / Locator、关联已接受页面和先前发现及处理结果。

重新打开候选和固定版本原始位置，不只依赖生成摘要、先前答案、注释、文件名或目录名。

#### 审核步骤

使用 references/ai-review-checklist.md 和各选定 Profile，按声明的来源 / Profile / 问题范围及验收标准检查完整性。不要求非活动 Profile 可选概念；仅当声明范围要求或其缺失导致重要 Claim 无依据时才指出。

1. 枚举变化范围内重要 Claim 和关系。
2. 通过 Adapter 解析各引用来源 / 版本及 Locator。
3. 验证证据支持精确措辞、范围、关系类型和方向。
4. 质疑 always、never、all configurations、required、guaranteed 等绝对化措辞及对应中文表达。
5. 检查活动 Profile 相关来源单元和上下文：按需涉及需求、理由、设计章节、图示、接口、实现、测试或部署证据，只检查 Adapter 实际可重开的内容。
6. 仅在与任务及 Profile 语义相关时检查职责、接口、依赖、工作流、生命周期、适用性和执行顺序。
7. 将 Claim 状态与 Evidence 状态、来源新鲜度对照。
8. 判断是否遗漏应记录的来源依赖或受影响页面。
9. 检查人工编辑、已接受内容、批准记录和 Change Set 状态未被覆盖或复用于其他快照。
10. 比较关联页面中的矛盾、重复概念、过期 Claim 和无依据泛化。
11. 检查索引摘要是否忠实、重要页面是否缺少有用导航，以及敏感内容是否在上下文中实际暴露。Capture 的新发现对照原始证据，生成者先前答案不是证据。
12. 返回简明可验证发现，包含精确 Claim ID、页面 / Locator、来源证据、问题、严重度和必需修正。

#### 严重度与决策

- **BLOCKER**：伪造证据、实质错误系统模型、无依据安全断言或错误的重要行为 / 设计关系。
- **MAJOR**：重要 Claim 证据不足、配置 / 变体范围错误、主要生命周期 / 接口遗漏、溯源断裂或批准 / 状态完整性失败。
- **MINOR**：较弱定位、小型不一致或非关键细节缺失。
- **INFO**：可选改进或后续调查。

决策：
- **PASS**：无 BLOCKER / MAJOR，重要 Claim 有充分依据且范围正确。
- **REVISE**：存在可修复问题。交回生成 / 更新流程，修正后以新候选重跑完整 Lint。
- **REJECT**：存在根本可靠性问题，保留报告并终止当前 Change Set。

评分不能覆盖阻断问题。必需范围无法检查时不得 PASS，必须披露。

#### AI Review 执行失败

本阶段未执行、中断或未通过范围 / 快照验证时：
- 执行状态 NOT_RUN 或 INVALID。
- 决策 null。
- Change Status 保持 pending_llm_review。
- 运行结果 BLOCKED。
- 统一报告解释失败。
- 不进入人工批准。

### 统一输出

按 references/change-progress-template.md 在快照外持久化阶段状态及对应产物。候选树保持只读。

按 references/lint-report-template.md 输出：
- 确定性逐项结果及发现。
- AI Review 执行元数据、同上下文限制、审核范围、发现、分诊和 PASS / REVISE / REJECT。
- 精确候选 / 来源绑定和版本。
- 明确 NOT RUN / PARTIAL 检查及影响。
- 整体门禁建议和下一安全操作。

只有 Phase 1 PASS 且 Phase 2 COMPLETED、决策 PASS 时整体 PASS。仅确定性诊断或不完整范围映射为 PARTIAL；意外缺失 / 无效必需 AI Review 映射为 BLOCKED；未解决确定性失败或 REVISE / REJECT 映射为 FAIL。这些情况均不是整体 PASS。

## 权限边界

Lint 及内部 AI Review 只读，不批准、合并、发布或修改候选。人工批准是独立必需门禁，发布还需要单独明确授权。
