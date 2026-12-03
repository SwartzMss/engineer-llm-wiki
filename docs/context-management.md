# 有界 Ingest 上下文管理

## 1. 目的

将来源读取限制在具体知识目标和最小有效 Source 范围内，并且只应用选定的 Knowledge Profile。本文定义发现信息复用、任务执行和续接方式；不定义 Session 生命周期或恢复运行时。

## 2. 信息来源与权威记录

- **Init Discovery Snapshot（初始化发现快照）**：由 Adapter 提供、绑定到不可变 Source Revision 的导航提示。它不是行为证据。
- **Analysis Plan（分析计划）**：一次 Ingest 运行唯一的任务登记表，规范路径为 `wiki/_meta/changes/<change-id>/analysis-plan.md`，由 Change Set 和 Snapshot Binding 共同引用。它包括选定的 Profile ID、任务范围、验收标准、状态、输出引用和下一步操作。候选冻结后 Plan 不可变；Profile ID 仅描述运行范围，不是规范 Wiki Schema 字段。
- **Canonical knowledge（规范知识）**：已完成的发现保存在符合 Profile 的知识页面和 Claim / Evidence 记录中。页面组织和可选概念由选定 Profile 决定，不由通用实体清单决定。
- **Detailed Task Record（详细任务记录）**：可选记录。仅在工作部分完成 / 受阻 / 中断，或者复杂任务需要任务级抽取约定或补充分析记录时创建。

Task 是有界的知识目标，不等同于一个文件、类、Source 或 Profile。一个 Task 可以覆盖多个 Source 和 Profile，只要它们共同回答一个目标。首轮 Ingest 通常使用一个 Task 覆盖请求的理解范围；只有在目标相互独立、验收标准有实质差异或范围难以管理时才拆分。跨 Source / 跨 Profile 综合仍然属于 Ingest。

## 3. 发现信息的归属与复用

Init 通过对应 Source Adapter 负责初始发现，并在 Initialization Report 中记录精简的 Source Discovery Snapshot。Ingest 应复用该 Snapshot：

1. 对照 Source Manifest 和 Init Report，验证 Source 身份、Adapter、访问状态和精确不可变 Revision ID。
2. 只有在 Source 身份、Revision 以及相关访问 / 检出状态仍然一致时，才复用候选 Locator。
3. 通过 Adapter 读取适用的来源指令。对于 Git 和 filesystem Source，这包括授权范围内适用的 \`AGENTS.md\` 文件（普通来源不要求存在）；不得假设其他 Adapter 也采用这一约定。
4. 如果 Snapshot 缺失、不完整或已过期，只刷新受影响的 Source / 范围，并记录原因。
5. 已存在有效 Init 数据时，不要重新构建全来源清单。
6. 对于 Git Source，受跟踪工作区存在未提交修改时，禁止基于固定 commit 进行证据分析。未跟踪文件必须排除，或确认其与当前范围无关。其他来源类型执行对应 Adapter 的一致性检查。

Snapshot 条目、文件名、目录名、构建目标、标题和注释都只是导航提示，不是行为或领域含义的证明。

## 4. 来源读取策略

每个 Task 都遵循以下步骤：

1. 从任务目标和验收标准出发；使用选定 Profile 确定重要的来源单元、概念和关系。
2. 在可用时使用 Adapter 提供的搜索 / 发现能力，然后读取最小且有用的原始来源单元。根据任务，这些单元可以是章节、需求、表格、图示、代码声明 / 实现、配置或测试。
3. 在读取原始来源单元并形成证据前，搜索结果、标题、文件名、符号和结构提示都只能作为导航辅助。
4. 只有当当前证据表明还需要其他来源单元才能满足任务时，才扩大读取范围。按任务所需程度跟进调用路径、生命周期或跨来源关系。
5. 对大型来源使用定向 Locator 或逻辑章节。如果输出被截断，应检查精确缺失范围；绝不能把截断输出作为完整证据引用。
6. 检查时记录精确的 Adapter 定义 Locator、Source ID 和不可变 Revision ID。使用转换内容时保留 Adapter / 抽取来源信息。
7. 除非存在矛盾、上下文缺失或版本变化，否则避免重复读取相同范围。
8. 满足验收标准后停止。需要继续时创建后续 Task，不要静默扩大范围。

不得强制设置通用文件数量或 Token 数量上限。任务范围变得难以管理时，应拆分任务。

## 5. 规划与任务完成

在深入读取来源前，创建一份精简的 Analysis Plan，保存到 `wiki/_meta/changes/<change-id>/analysis-plan.md`，并在 Change Set 中记录 `analysis_plan_ref`。它只列出声明的 Source / Profile 范围内的任务；Source Manifest 仍然是 Source 身份和版本的权威记录。候选冻结前可更新 Plan；冻结后必须保持字节不变，并由 Snapshot Binding 的路径、Plan ID 和 SHA-256 绑定。

每个 Task 记录其适用的 Profile ID、目标、参与的 Source 范围、不可变版本、依赖、排除项、验收标准、一个状态（\`pending\`、\`in_progress\`、\`complete\`、\`partial\` 或 \`blocked\`），以及输出引用 / 下一步操作。只有在多个字段、比较或关系追踪确实需要时，才添加任务级抽取约定。

只有当验收标准已经满足，且发现已持久化到符合 Profile 的规范页面和 Claim / Evidence 记录中，Task 才能标记为 \`complete\`。任务完成不要求额外创建 Task Record。更新 Analysis Plan 中的输出引用即可。

只有在已验证发现或未解决工作尚未体现在规范输出中、任务为 partial / blocked / interrupted，或者补充任务细节确实有用时，才创建 Detailed Task Record。不得仅为重复 Claim / Evidence 或页面内容而创建 Task Record。

## 6. 中断与续接

如果执行在完成前停止：

1. 将 Plan 中任务状态更新为 \`partial\` 或 \`blocked\`，并记录精确的下一步操作。
2. 只有当 Plan 和规范输出无法保留安全续接所需的已验证发现、已检查范围或未解决细节时，才保存部分 Task Record。
3. 在 Analysis Plan 运行摘要中记录未完成 Task ID、缺口和下一步操作。
4. 后续调用时，先重新验证 Source Manifest Revision 和 Wiki 基础 / 候选 Revision。未冻结的 Ingest 可继续更新工作中的 Plan；已冻结候选必须先验证 Snapshot Binding，再从重建后的候选树读取绑定的 Analysis Plan。不得从工作区副本、旧会话或相同文件名的其他 Plan 恢复 Profile / Task 范围；冻结后若需修改 Plan，必须创建新的候选快照和 Binding。只有在 Plan 验证后，才读取与当前任务相关的可选 Task Record。
5. 只有当来源 Revision 和输出引用仍然有效时，才复用已完成任务。

Analysis Plan 是正常情况下唯一的续接记录和运行摘要。可选 Task Record 仅在必要时补充它；不使用 Session ID、Checkpoint、Context Pack、Handoff Note 或独立恢复协议。

## 7. 多来源任务

跨来源分析是 Ingest 的一部分，不是独立 Skill 或工作流阶段。只有当用户目标确实需要时，才在现有 Analysis Plan 中增加综合任务。该任务需要列明参与的 Source、不可变 Revision、相关 Profile 视角、页面，以及需要验证的具体关系或问题。

复用规范 Source / Profile 页面和 Claim / Evidence；只重新读取验证跨边界发现所需的来源范围。尽可能验证关系两端，并将未解决端点、冲突和无法访问的 Source 作为明确限制保留。只有当可选 Task Record 包含尚未体现在规范知识中的部分发现或补充发现时，才读取它。

## 8. 覆盖范围与状态边界

Task 状态属于工作流元数据，不是 Claim、Evidence、Change Set、Review、Human Decision 或 Publication 状态。

Task 完成表示其声明的验收标准已经满足；它不意味着已经穷举覆盖某个 Source、Profile 或整个工作区。
