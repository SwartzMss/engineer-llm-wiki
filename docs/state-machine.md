# 工作流与状态模型

Change Set 记录结构定义在 \`references/change-set-template.md\`。所有拟议的 Wiki 变更都使用该模板作为通用记录；本文的状态规则定义各状态允许表达的含义和转换方式。

## 1. 状态域必须相互独立

工作流**不得**使用同一个状态字段同时表示 Claim 的真实性和 Wiki 变更的批准状态。

| 状态域 | 适用对象 | 回答的问题 |
|---|---|---|
| Claim status | 一条原子化知识观点 | 当前证据对这条陈述的支撑程度如何？ |
| Evidence status | 一个来源 Locator | 在固定版本上，这条精确来源引用能否解析并可信使用？ |
| Page content status | 一个 Wiki 页面 | 页面处于候选、已接受、过期还是已被替代状态？ |
| Change status | 一个拟议的 Wiki Change Set | 该候选变更处于质量检查与批准流程的哪个阶段？ |
| Review execution status | 一次 Lint 调用中的 AI Review 阶段 | 该阶段是否完成，结果是否绑定到候选 / 来源快照？ |
| Review decision | 统一 Lint Report 中一次有效且已完成的 AI Review 结果 | AI Review 的结论是什么？ |
| Human decision | 一条人工决策记录 | 获授权的人作出了什么决定？ |
| Publication status | 一个已接受的 Wiki Revision | 该版本是否属于已接受 / 已发布的 Wiki 历史？ |
| Run outcome | 一次工作流执行 | 本次执行是通过、部分完成、受阻还是失败？ |

绝不能从一个状态域推断另一个状态域。Claim 为 \`verified\` 不代表其页面已经获批；Review 为 \`PASS\` 不代表变更已经发布。

## 2. Claim 状态

规范值：

- \`verified\`：当前且可解析的证据直接支撑该 Claim 的精确陈述及其声明范围。
- \`inferred\`：该陈述是基于引用证据作出的明确、有界推导；推理过程和假设均已记录。
- \`unknown\`：证据不足、不可用或存在歧义。
- \`stale\`：一个或多个重要来源版本或 Locator 已变化，尚未重新验证。
- \`contradicted\`：当前证据与该 Claim 冲突，且冲突尚未解决。

允许的状态转换：

| 起始状态 | 目标状态 | 条件 |
|---|---|---|
| unknown | inferred | 已记录可追溯的推导，但无法获得直接证明 |
| unknown | verified | 已定位并检查直接证据 |
| inferred | verified | 现在有直接证据支撑该精确陈述 |
| verified / inferred | stale | 支撑来源版本 / Locator 发生变化或变得不可访问 |
| verified / inferred | contradicted | 新证据与陈述冲突 |
| stale | verified / inferred / unknown / contradicted | 重新验证后确定新的状态 |
| contradicted | verified / inferred / unknown | 通过检查权威证据解决冲突 |

状态转换**必须**保留此前的状态值和审核历史。不得静默覆盖曾经审核过的 Claim。

## 3. Evidence 状态

规范值：

- \`valid\`：Source ID、不可变 Revision ID 和 Adapter 定义的 Locator 均已在精确来源版本上成功解析。
- \`unverified\`：记录已存在，但尚未针对固定版本完成解析。
- \`stale\`：被引用的来源版本或 Locator 已变化。
- \`inaccessible\`：当前无法访问来源。
- \`conflicting\`：不同来源意见不一致，或该 Locator 支持互不兼容的解释。
- \`redacted\`：有意不复制敏感来源内容；保留 Locator 和脱敏原因。

Evidence 状态与 Claim 状态相互独立。例如，Claim 可以是 \`unknown\`，但它引用的现有 Evidence 全部为 \`valid\`，因为这些来源并没有回答当前问题。

## 4. Page 内容状态

规范值：

- \`candidate\`：已生成或编辑，但尚未发布的内容。
- \`accepted\`：通过必需门禁并经人工批准后，已纳入被接受 Wiki Revision 的内容。
- \`stale\`：一个或多个重要 Claim / Evidence 引用需要重新验证。
- \`superseded\`：已被后续接受的页面 / Revision 替代；保留历史和链接。

页面内容状态不等同于 Change Set 状态。候选内容的工作流状态由其 Change Set 记录；发布后，页面内容状态变为 accepted。来源变化可以使已接受页面变为 stale，但不会删除其历史接受记录。

页面内容状态转换：

| 起始状态 | 目标状态 | 条件 |
|---|---|---|
| candidate | accepted | 所属 Change Set 已获批准并被显式发布 |
| accepted | stale | 支撑来源证据发生变化或变得不可用 |
| accepted | superseded | 替代页面 / 变更已获接受并发布 |
| stale | accepted | 新候选重新验证受影响 Claims、通过全部门禁并发布 |
| stale | superseded | 已发布修正后的替代页面 |

被拒绝的候选内容绝不会改变已接受页面。拟议删除时，必须保留当前已接受页面，直到删除 Change Set 获批并发布；此后旧页面才变为 superseded，或作为历史页面保留。

## 5. Change Set 状态

规范值：

| 状态 | 含义 | 允许的后续状态 |
|---|---|---|
| \`draft\` | 候选内容正在生成或修订 | \`lint_failed\`、\`pending_llm_review\`、\`rejected\` |
| \`lint_failed\` | 确定性检查发现阻断性错误 | \`draft\`、\`rejected\` |
| \`pending_llm_review\` | 确定性 Lint 已通过；统一 Lint Skill 正在执行或等待其内部 AI Review 阶段。如果该阶段无法运行，Change Set 保持此状态，Run outcome 为 BLOCKED。 | \`llm_changes_requested\`、\`pending_human_review\`、\`rejected\` |
| \`llm_changes_requested\` | Review 返回 REVISE | \`draft\`、\`rejected\` |
| \`pending_human_review\` | 统一 Lint 门禁已完成，确定性检查 PASS 且 AI Review PASS；等待人工处理 | \`human_changes_requested\`、\`approved\`、\`rejected\` |
| \`human_changes_requested\` | 人工要求修改 | \`draft\`、\`rejected\` |
| \`approved\` | 人工批准了精确的候选快照 | \`published\`、\`approval_stale\` |
| \`approval_stale\` | 当前快照已不再匹配其批准绑定 | \`draft\`、\`pending_llm_review\`、\`rejected\` |
| \`published\` | 已获批准的候选内容被显式纳入已接受的 Wiki 历史 | \`superseded\` |
| \`rejected\` | 候选内容已被拒绝；作为不可变审计历史保留 | 终态 |
| \`superseded\` | 后续已接受的 Revision 替代了该已发布 Revision | 终态 |

### 状态转换守卫

| 转换 | 必需条件 |
|---|---|
| draft → lint_failed | Lint 报告存在尚未解决的必需检查失败 |
| draft → pending_llm_review | 本次 wiki-lint 调用中的确定性 Lint 阶段返回 PASS，且内部 AI Review 阶段开始 |
| lint_failed → draft | 已修复阻断性 Lint 问题 |
| pending_llm_review → llm_changes_requested | Review execution status 为 COMPLETED；报告有效并绑定精确候选 / 来源快照；Review 返回 REVISE |
| pending_llm_review → pending_human_review | AI Review execution status 为 COMPLETED；统一 Lint Report 中对应章节有效并绑定精确候选 / 来源快照；Review 返回 PASS，且不存在 BLOCKER / MAJOR 问题 |
| pending_llm_review → rejected | Review execution status 为 COMPLETED；报告有效并绑定精确候选 / 来源快照；Review 返回 REJECT |
| llm_changes_requested → draft | 已确认问题并准备修订候选 |
| pending_human_review → human_changes_requested | 人工记录 request_changes |
| pending_human_review → approved | 人工针对精确快照记录 approve |
| pending_human_review → rejected | 人工记录 reject |
| human_changes_requested → draft | 已接受按要求实施修改 |
| approved → published | 人工明确授权发布；发布精确的已批准候选；其持久化发布回执已完成，并且已根据目标历史验证 |
| approved → approval_stale | 绑定的 Revision、Diff、范围或相关来源发生变化 |
| approval_stale → draft | 重新评估影响并准备新的候选 |
| published → superseded | 已发布的替代版本覆盖该 Change Set 仍拥有的全部页面版本；没有当前 accepted 或 stale 页面仍将其作为 owner |

Superseded 必须在页面版本粒度上评估后，才能改变 Change Set 状态。例如，C1 发布页面 A 和 B，之后 C2 只替代 A：A 的 owner 变为 C2，B 仍属于 C1；因此 C1 仍保持 published。不得仅为了退役 C1 就转移 B 的 owner 或使其发布回执失效。只有当没有当前 accepted 或 stale 页面版本仍依赖 C1 的 owner 关系时，才将 C1 标记为 superseded。历史 Query 应根据请求的 Wiki 快照解析当时的状态和回执。

### Review 执行状态与 Run outcome

Review 执行状态与 Change Set 状态、AI Review 决策都相互独立。只能使用以下值：

- \`NOT_RUN\`：未执行 AI Review，或未能完成。
- \`RUNNING\`：当前 Agent 正在执行 AI Review。
- \`COMPLETED\`：当前 Agent 已完成报告，并检查了必需范围以及精确候选 / 来源快照绑定。
- \`INVALID\`：虽然返回了报告，但报告未通过校验（例如快照错误、未经授权的修改或缺少强制范围）。

AI Review 决策仍然是统一 Lint Report 中的独立字段，且只能是 \`PASS\`、\`REVISE\` 或 \`REJECT\`。只有当 Review execution status 为 \`COMPLETED\` 且报告有效时，该字段才允许非 null。\`NOT_RUN\`、\`RUNNING\` 和 \`INVALID\` 都不是 Review 决策。

Review 执行状态转换：

| 起始状态 | 目标状态 | 条件 |
|---|---|---|
| \`NOT_RUN\` | \`RUNNING\` | wiki-lint Skill 在确定性 Lint PASS 后启动内部 AI Review 阶段 |
| \`RUNNING\` | \`COMPLETED\` | 当前 Agent 完成报告，并验证必需范围及精确候选 / 来源快照绑定 |
| \`RUNNING\` | \`NOT_RUN\` | Review 被中断，或没有生成完整报告 |
| \`RUNNING\` | \`INVALID\` | 报告已返回，但未通过范围、只读或快照校验 |
| \`INVALID\` | \`RUNNING\` | 当前 Agent 修正候选或报告输入后重新启动 Review |

候选内容或来源快照发生实质变化时，必须重新执行 Review；将当前执行状态重置为 \`NOT_RUN\`，并清空当前决策，同时将此前报告保留在审计历史中。

Run outcome 是执行级状态，只有 \`PASS\`、\`PARTIAL\`、\`BLOCKED\` 或 \`FAIL\`，定义见 docs/failure-handling.md。\`BLOCKED\` 表示必需前置条件或门禁阻止安全继续；它绝不是 Change Set 状态或 AI Review 决策。

如果确定性 Lint 尚未对全部必需范围返回 PASS，不得将 Change Set 转换为 \`pending_llm_review\`：保持 \`draft\`（如果存在阻断性确定性问题，则为 \`lint_failed\`），并按情况将 Run outcome 设置为 \`PARTIAL\` 或 \`BLOCKED\`。确定性检查 PASS 后，Change Set 进入 \`pending_llm_review\`，同时由同一次 wiki-lint 调用执行 AI Review。如果未执行该阶段，或结果无效，则 Change Status 保持 \`pending_llm_review\`，Review execution status 设置为 \`NOT_RUN\` 或 \`INVALID\`，Review decision 设置为 null，Run outcome 设置为 \`BLOCKED\`。不得进入人工审核阶段。

必需检查如果为 NOT RUN 或 PARTIAL，就不能满足 Lint PASS 守卫。生成后必须有意执行 AI Review 阶段；预期在同一上下文中执行，并且必须披露这一点。不得从 LLM 决策推断人工批准。

失败或不可用的检查**不得**表示为 PASS。如果必需检查无法执行，候选内容保持当前 Change Set 状态，Run outcome 为 \`PARTIAL\` 或 \`BLOCKED\`；不得进入人工批准。

## 6. Review 决策

AI Review 只能使用：

- \`PASS\`：没有 BLOCKER 或 MAJOR 问题；重要 Claims、Evidence、范围和完整性均可接受。
- \`REVISE\`：仍存在一个或多个可修复问题。
- \`REJECT\`：候选存在根本性的可靠性问题、伪造证据或反复出现的严重错误，不适合接受。

严重级别为 \`BLOCKER\`、\`MAJOR\`、\`MINOR\` 和 \`INFO\`。任何 BLOCKER 或 MAJOR 问题都禁止 PASS。评分不能覆盖阻断性问题。

人工决策只能使用：

- \`approve\`
- \`request_changes\`
- \`reject\`

只有获授权的人可以创建人工决策。AI Review PASS 是建议，不是批准。

## 7. 门禁顺序与不变量

1. 生成候选页面和报告。
2. 对候选内容调用一次 wiki-lint。
3. 在该调用的 Phase 1 执行结构 / 溯源检查；继续前先解决阻断性问题。
4. 确定性检查 PASS 后，同一次调用在 Phase 2 执行 AI Review，并记录到统一 Lint Report。
5. 解决 REVISE 问题，并针对新候选重新运行完整 Lint Skill（两个阶段都必须执行）。
6. 向人工审核者展示精确候选快照和审核材料。
7. 记录绑定到候选快照的人工决策。
8. 只有在获得人工明确批准和发布授权后才能发布。

不变量：

- 发布之前，任何候选内容都不得视为已接受知识。
- 每个已发布变更都必须带有 \`publication_record_ref\`。仅有 accepted / published 标签，不能使知识具备可查询性：Query 必须根据实际目标历史，验证匹配的绑定、已完成回执和已观察到的最终提交。对于缺少、不完整或无效回执的变更，应禁止查询；其他已验证的无关发布知识仍然可以查询。发布进度使用布尔值 / commit 观察结果，不新增规范状态；参见 docs/publication-recovery.md。
- Query 默认只查询 accepted / published 知识。
- Query capture 是一个新的 draft Change Set，必须经过相同门禁，即使来源 Revision 没有变化。索引可见性由页面 / 变更状态决定；日志事件本身不会授予批准或发布权限。只读 Query 日志记录和冻结快照处理见 docs/wiki-maintenance.md。
- 被拒绝的候选和此前报告必须作为不可变审计历史保留。
- 每次 Review / Approval 都必须绑定精确版本和范围。
- 冻结后的候选记录是快照；冻结后的实时状态进度和报告按 references/change-progress-template.md 在外部 Registry 保存进度及阶段引用，直到归档。发布元数据最终化遵循 docs/human-review.md，且不得改变已审核的知识内容。
- 批准后任何实质性变化都会使该批准失效。
- 任何 Skill 都不得批准自己生成的内容，也不得静默发布 / 合并。
- AI Review 缺失或无效时，Review execution status 设置为 \`NOT_RUN\` 或 \`INVALID\`，Review decision 设置为 null，Run outcome 设置为 \`BLOCKED\`；Change Status 保持 \`pending_llm_review\`。AI Review 在当前 Agent 上下文中执行。
- 用户明确要求在某个阶段停止时，遵循 docs/skill-contracts.md，而不是将其视为能力失败：candidate-only 在 Lint 前保持 draft；如果用户限定只执行 Lint 且省略 Review，则保持 pending_llm_review、执行状态 NOT_RUN、决策 null，整体工作流为 PARTIAL，并单独说明已完成的请求阶段。

## 8. 批准绑定与失效

每条批准记录**必须**绑定：

- change_id；
- 候选 Wiki commit（如果不存在 commit，则绑定精确 patch / diff 摘要）；
- 基础 Wiki commit；
- 已变更页面 ID 和路径；
- Source Manifest 版本 / 摘要；
- 相关 Source ID 和不可变 Revision ID；
- 统一 Lint Report ID / 摘要（包括确定性检查和 AI Review 结果）；
- 人工决策、审核者、时间戳和理由。

如果已批准的 Wiki diff / 候选 commit、已审核页面范围、相关来源 Revision、相关 Manifest 映射、统一 Lint Report 或影响集合发生变化，批准即变为 stale。如果无关 Source 更新，且能够证明已批准范围的来源快照和依赖未变化，则不必使批准失效。必须记录影响评估；存在不确定性时，应保守地使批准失效。

## 9. 重新审核范围

发生修改请求或批准过期后：

- 针对候选结构重新运行完整 Lint Skill，包括确定性检查，以及对变更 Claims / 页面、依赖页面和明确建模关系执行 AI Review。
- 纳入此前的问题及其处理结果。
- 针对新的精确快照重新取得人工决策。

不得将此前的 PASS 当作已经审核过变更后的内容。
