# Lint 内部 AI Review 阶段

## 1. 策略

Engineering LLM Wiki 只有一个面向用户的统一质量检查入口：\`skills/wiki-lint/SKILL.md\`。

该 Skill 按顺序执行两个内部阶段：

1. 确定性结构 / 溯源 Lint。
2. 确定性 Lint PASS 后执行 AI Review。

当前 Coding Agent 在生成内容时使用的同一个对话和上下文中执行 AI Review。不要求 Subagent、第二个对话、单独的模型调用、外部编排服务或上下文隔离能力。

这是自我审核。它可以发现事实错误、缺乏支撑的 Claims、薄弱证据、遗漏和矛盾，但不提供独立审核保证。报告和文档**必须**称其为 AI Review，不得称为 Independent Review。

AI Review 不是单独调用的 Skill，也不生成独立报告。它的执行元数据、发现和决策都记录在统一 Lint Report 中。

## 2. 角色

- **wiki-lint Skill / 当前 Agent**：执行确定性检查，然后执行 AI Review，将两个阶段的结果合并到一份报告，并将发现返回给生成 / 更新工作流。
- **Generation / Update 工作流**：在新候选中修复 REVISE 问题，并重新运行完整 wiki-lint Skill。
- **人工审核者**：检查候选 Diff 和统一 Lint Report，然后作出批准决策。

同一个 Agent 可以切换到批判性审核立场，并重新打开被引用的来源证据，但**不得**声称这就创建了新的上下文或实现了独立验证。

## 3. 执行顺序

对于会生成候选内容的工作流（Ingest 或 Update），除非用户明确要求更窄的阶段边界：

1. 对候选内容调用一次 \`skills/wiki-lint/SKILL.md\`。
2. 执行必需的确定性 Lint 范围，并验证精确快照绑定。
3. 如果确定性 Lint 为 FAIL，在生成 / 更新工作流中修复阻断问题，然后重新运行完整 Lint Skill。不得对未通过确定性校验的候选执行 AI Review。
4. 如果确定性 Lint 为 PARTIAL，或必需检查为 NOT RUN，应披露限制；不得声称整体 PASS，也不得进入人工批准。
5. 确定性 Lint PASS 后，同一次 Skill 调用自动在当前上下文中执行 AI Review。
6. 重新打开候选 Wiki 和固定版本的来源证据。不得只依赖生成摘要或此前写下的结论。
7. 将 AI Review 执行状态、决策和发现记录在与确定性检查相同的 Lint Report 中。
8. 如果 AI Review 返回 PASS，统一质量门禁为 PASS，候选可以进入 Human Approval。
9. 如果 AI Review 返回 REVISE，修复问题，并针对新候选重新运行完整 Lint Skill。
10. 如果 AI Review 返回 REJECT，终止当前 Change Set，并保留统一报告。

Agent **不得**仅仅因为自己执行过生成，就跳过 AI Review。进入 AI Review 阶段必须是有意执行的操作，使用内部检查清单，并披露同上下文限制。

用户可以明确要求只执行确定性 Lint 以进行诊断。在这种情况下，AI Review 状态为 NOT_RUN，结果不代表整体质量门禁 PASS，候选也不能进入人工批准或发布。

## 4. 审核范围与证据

审核候选变更及其相关依赖，并根据 Analysis Plan（Ingest）或 Update Report（Update）中记录的选定 Profile ID 检查 Change Set 的受影响 Source / 页面范围是否一致：

- 重要 Claims 及其精确来源 Evidence。
- Source 身份和不可变 Revision ID。
- Claim 措辞、范围、状态和证据时效性。
- Page-Source Map 是否遗漏重要来源依赖、受影响页面，及索引摘要能否忠实反映内容。
- 相关已接受页面中的矛盾、重复内容和过期陈述。
- 候选 Diff、人工编辑、批准记录和 Change Set 状态。
- 必需范围、遗漏、未解决问题和未完成的检查。

只要可能，Agent 就必须在固定版本上重新打开来源位置。生成摘要、先前答案、注释、文件名和目录名本身都不是证据。

## 5. 统一报告要求

单份 Lint Report **必须**记录：

- Lint Report ID 和 Change ID。
- 快照绑定引用和预期摘要。
- 候选 Wiki commit 或精确 Diff 摘要，以及基础 commit。
- Source Manifest 版本 / 摘要，以及相关 Source ID / 不可变 Revision ID。
- 选定的 Profile ID，以及从 Analysis Plan（Ingest）或 Update Report（Update）取得的任务 / 验收标准；Ingest 必须同时记录已验证的 Plan 路径、Plan ID 和精确文件 SHA-256。
- 确定性 Lint 结果和每项必需检查结果。
- AI Review 执行状态和决策。
- Review 模式：\`same_context_self_review\`。
- 与生成使用相同上下文：true；独立验证：false。
- 已审核的页面和 Claims。
- 问题列表，包含严重级别、精确 Claim ID、页面 / Locator、来源证据、问题和必需修正。
- 生成阶段需要修复的事项、确实需要人工决策的问题，以及非阻断 Unknown / 限制。
- 明确未检查的范围和未完成的检查。
- 整体质量门禁建议。

不得包含隐藏的思维链。只提供简明发现和可验证证据。不得创建独立 AI Review 报告。

## 6. 决策与重试

- **PASS**：不存在 BLOCKER 或 MAJOR 问题；重要 Claims 有证据支撑且范围正确。统一 Lint 门禁通过；进入 Human Approval，而不是直接发布。
- **REVISE**：仍存在可修复问题。将 Change Set 退回 draft，处理问题，并针对新候选重新运行完整 Lint Skill。
- **REJECT**：存在根本性可靠性问题。保留统一 Lint Report；实质性的新尝试必须使用新的 Change ID。

每个发生实质变化的候选都需要重新执行完整 Lint，包括新的 AI Review 阶段。不得将 PASS 结果复用于候选、来源快照或审核范围已变化的情况。

## 7. 边界

该工作流不要求宿主提供原生 Subagent API、多次模型调用或上下文隔离。宿主只需要允许当前 Agent 读取 Lint Skill 和内部检查清单、检查候选及固定来源，并写入统一 Lint Report。

人工批准和显式发布仍然是两个独立的必需门禁。AI Review PASS 不等于人工批准。
