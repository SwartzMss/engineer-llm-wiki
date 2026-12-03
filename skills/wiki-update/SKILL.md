---
name: wiki-update
description: 在来源版本变化或明确请求知识沉淀时维护工程 Wiki，保留 Profile 范围、证据溯源、人工编辑和批准有效性。
---

# wiki-update

## 目标

来源变化后刷新受影响知识，或将明确要求保存的 Query 发现留为候选知识。应用最小相关 Profile 集合，保留现有知识视角，使每条重要 Claim 关联不可变来源版本上的精确 Evidence。

这是由 Source / Profile 驱动的共享流程，不以代码或仓库为先。

## 规范性引用

遵循：

- `docs/skill-contracts.md`
- `docs/knowledge-profiles.md`
- `docs/source-model.md`
- `docs/ai-review-execution.md`
- `docs/wiki-schema.md`
- `docs/question-driven-extraction.md`
- `docs/claim-evidence-model.md`
- `docs/state-machine.md`
- `docs/human-review.md`
- `docs/failure-handling.md`
- `docs/language-policy.md`
- `docs/wiki-maintenance.md`
- `docs/snapshot-binding.md`
- `docs/publication-recovery.md`

只加载受影响知识及目标所需 Profile。使用 `references/page-source-map-template.md`、`references/update-report-template.md`；Query Capture 还使用 `references/query-capture-template.md`。

## 模式

- **来源更新**：比较旧、新不可变版本，将变化的原生定位映射到依赖 Evidence / Claim / Page，重新验证知识。
- **Query Capture**：用户明确要求保存、记录或更新 Query 发现。来源版本可以不变；创建经审核的知识 Diff，不虚构来源变化。

两种模式都使用候选分支 / worktree 和下述共同收尾。普通 Query 不授权 capture。Wiki 未初始化 Manifest / 已接受基础版本时，写入前路由到受支持 Init，不虚构基线。

## Profile 范围解析

按知识目标和被维护知识选择，不仅凭来源类型、扩展名、路径或仓库存在选择。

### 来源更新

1. 通过 Map 和关联 Claim / Evidence 解析受影响页面。
2. 检查每页所属 Change Set 及可用的原 Analysis Plan / Update Report，恢复实际应用的 Profile ID。
3. 加载重验所需最小集合。页面可有多个视角，保持 Claim 区分。
4. 页面路径、标题、类型、目录名只作导航，不能作为权威归属。
5. 历史归属不可得时不虚构 ID 或静默重新分类。检查页面与原始证据，选择最窄且有依据的解释视角并披露缺失归属。多个解释实质改变结果且无法解决时，相关语义 Claim 保持 stale，报告 PARTIAL / BLOCKED 等待澄清。
6. 更新增加新视角时，按明确目标选择 Profile，按需创建独立 Claim / 有证据内容。不覆盖或重标现有 Claim，伪装其一直属于新 Profile。
7. 仅需重验跨来源边界或知识视角的重要关系时增加 `architecture-synthesis`，必须搭配领域 Profile，不单独启用。

### Query Capture

1. 按明确保存请求和发现的知识目标选择最小集合。
2. 解析已有 Page / Claim / Evidence 上下文及可用的原 Profile 指导。
3. 保留现有视角。比较设计意图与实现可能需要 `spec-design`、`code` 和 `architecture-synthesis`；单视角发现不要求全部。
4. 在 Update Report 记录实际应用的 Profile ID，不为路由向 Page、Claim、Evidence、Manifest、Map 或 Change Set 增加 Profile 字段。

验证 Profile frontmatter 的 `profile_id` 与选定 ID 完全一致。必需 Profile 无可执行路径时报告限制，不静默替换。

## 前置条件

- Manifest v4 和 Map v2 存在且有效。
- 已有 Evidence 均符合 schema v2；空集合有效。
- 选定 Source ID 和不可变版本可由对应 Adapter 解析。
- Change Set 和 Map 标明相关来源 / 页面范围。
- 已接受 Wiki 基础版本、人工编辑工作状态及相关历史可用。
- 不覆盖未解决的用户变更。
- 目标和候选写入范围已明确获授权。

必需产物缺失或记录格式错误、版本不支持 / 不匹配时，停止且不写入，报告 INVALID。不推断别名、自动修复、迁移或回退。

Map 文件缺失或结构无效时，写入前停止 Update 并报告 INVALID。先从历史恢复精确有效 Map，或走另行获授权的 Init / 重建流程再重试；空 Map 不能证明已有页面覆盖。Map 结构有效但依赖 / 页面覆盖不全时，报告影响分析 PARTIAL，保守扩大审核范围。仅根据实际检查的页面和来源在候选中重建覆盖。必需覆盖未解决时，不得完整 Lint PASS 或进入人工批准。

当前可执行 Adapter 为 Git 与 filesystem。普通文件按 docs/filesystem-source.md 比较新旧 SHA-256 清单、识别新增 / 修改 / 删除；只使用精确版本和原生定位可解析的来源，不声称完整抽取不可读 / 不支持资料。

遵循 `docs/skill-contracts.md` 中明确的仅候选 / 仅确定性请求。仅候选在 Lint 前停止；仅确定性只运行 Phase 1，AI Review 标为 NOT_RUN，不是完整门禁 PASS，也不能进入人工批准。包括未提交候选在内的快照绑定遵循 `docs/human-review.md` 第 4 节。

## 来源更新步骤

1. 读取原 Manifest、Map、已接受 Wiki 版本、Change Set、相关 Plan / Update Report 和待处理人工编辑。
2. 通过 Adapter 解析选定来源当前不可变版本。可变分支、标签、时间戳、路径或检出名不是版本身份。Git 使用完整 SHA，仅在相关时检查 submodule 固定版本；filesystem 使用声明范围的 SHA-256 文件清单并保留历史清单。
3. 使用可用的 Adapter 版本比较 / 变更检测比较旧、新 Revision ID。Git 通过历史 / Diff 定位变化。
4. 变更检测不完整时把影响视为未知，不推断没有变化；扩大到最小安全重验范围，或报告 PARTIAL / BLOCKED。
5. 通过 Evidence 和 Map 将变化定位映射到全部受影响 Claim 和页面。覆盖不全不代表无影响；文件缺失或格式错误已在前置条件阻止流程。
6. 受影响 Evidence、Claim / Page 标为 stale，直到重新读取并验证。不修改无关知识。
7. 按上述规则确定每页 Profile 范围，区分设计意图、实现观察、测试结果等。
8. 按选定 Profile 重读变化单元及最小必要上下文。在新版本重验已有结论，重开原定位；支撑单元变化时创建新 Evidence。
9. 仅当端点、契约、需求、接口、配置或行为变化影响跨来源 / 跨 Profile 关系时重验。尽可能验证双方，否则保留明确缺口或冲突。
10. 与当前 Wiki 和已接受基础版本比较。保留人工编辑；AI 与人工编辑语义重叠时停止并报告冲突，不覆盖任何一方。
11. 只更新受影响页面及有依据的依赖；优先扩展现有页面。不重建无关页面，也不强制统一领域实体分类。
12. 只为实际检查的来源 / 版本 / 页面更新 Manifest 和 Map。新版本设 selected，旧版本设 historical，除非仍用于明确比较。保留 Evidence 引用的历史版本。
13. 在 Update Report 记录实际 Profile ID、Source / Profile / Page 范围、变化定位、影响评估、过期及重验结论、未解决缺口。
14. 评估批准失效。相关来源、Diff、Manifest 映射、候选内容或范围变化都会使先前批准过期。
15. 进入共同收尾。

## Query Capture 步骤

1. 确认明确授权和有界发现 / 范围。读取目标入口、已接受索引 / 页面、Manifest / Map、精确版本、所属变更 / 报告及人工编辑。
2. 选择并加载最小 Profile 集合，不仅凭文件类型或页面路径推断。
3. 选择最适合扩展的页面；范围独立且有持续复用价值时才建新页。一次性问题不建全局字段 / 实体。知识已准确表达时报告无操作。
4. 创建 origin 为 `query_capture` 的 draft Change Set，并按 `references/query-capture-template.md` 创建 `query-capture.md`。只记录有界问题摘要，不保存完整聊天。
5. 同一事实复用 Claim ID 和原 Evidence。新结论检查原始来源，创建有依据的 verified / inferred / unknown 原子 Claim。先前答案和 Wiki 摘要不是一手证据。
6. 证据缺失时，仅在请求授权的范围内做有界检查；否则记录缺口，Claim 保持 unknown。不能因用户想保存就把合理猜测设为 verified。
7. 仅需要时推导任务级字段；一次性细节放现有正文 / 表格。可能复用的字段 / 实体提出独立 Schema Extension 提案，不静默修改全局 Schema。
8. 准备候选 Page / Claim / Evidence 变更和 Map 依赖，保留已接受知识、人工编辑及历史。如实记录未变化版本；即使没有来源 Diff，也根据知识 Diff 评估批准失效。
9. 在 Update Report 和 capture 记录中保存实际 Profile ID。
10. 进入共同收尾，不绕过接受 / 发布门禁。

## 共同收尾

1. 在候选 Diff 同步上下文链接和 `wiki/index.md`。未发布发现不进入已接受导航；记录管理路径和知识页面变化。
2. 保存 Update Report 和实际 update / capture 事件，冻结候选。冻结后事件 / 报告交给编排方或按 `docs/wiki-maintenance.md` 保存到快照外。
3. 复核执行边界。在 Change Set 声明来源 / 页面范围，在 Update Report 记录 Profile ID，不给 Change Set 新增 Profile 字段。调用一次 `skills/wiki-lint/SKILL.md`：先确定性检查，PASS 后对精确候选和固定来源做同上下文 AI Review。不委派 Subagent 或开启其他对话。
4. AI Review 不可执行或无效时记录 NOT_RUN / INVALID、决策 null、Change Status `pending_llm_review`、运行 BLOCKED。用户选择仅确定性时单独报告范围内完成，不等于完整 PASS，不进入人工批准。
5. 展示版本摘要、影响 / capture 报告、实际 Diff、Profile ID、发现、待解决问题及停止边界。只有人工审核在范围内且必需门禁全部通过时才进入；保留人工批准与明确发布边界。

## 必需输出

- 更新 origin：`source_update` 或 `query_capture`。
- 实际 Profile ID 及各自知识目标。
- 旧 / 新版本摘要和变化定位清单；capture 明确说明来源版本是否未变。
- 受影响 Evidence、Claim、Page、依赖页面和影响评估。
- 已重验及仍 stale / unknown / contradicted 的结论。
- 人工编辑冲突评估和批准失效评估。
- 按需更新的页面、Claim / Evidence、Map、索引和上下文链接。
- 适用时的 capture 记录。
- Update Report、候选 Change Set、精确 Diff、实际事件 / 保存状态。
- 一份包含确定性与 AI Review 的 Lint Report，或请求停止边界对应的 NOT RUN 状态。
- 明确报告不可访问来源、不支持结构、未检查范围、抽取警告、冲突和剩余未知项。

## 失败处理

遵循 `docs/failure-handling.md`。无法确定不可变版本时不更新已接受 Claim。影响无法界定时报告 PARTIAL / BLOCKED 并保守扩大审核。Profile 归属存在实质歧义时，相关语义 Claim 保持 stale，提出最小必要澄清。人工编辑冲突时暂停相关页面等待人工处理。

## 安全

不静默覆盖人工内容。保留历史。不能仅因来源版本变化就把 Claim 标 verified；须重开 Evidence 并验证。未经明确人工授权，不自行批准、合并、推送或发布。
