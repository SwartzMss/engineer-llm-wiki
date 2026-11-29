# 严格质量门禁

## 1. 批准策略

任何生成的 Wiki 内容，在成为已接受知识之前，都必须依次通过：

1. 统一的 wiki-lint 质量门禁，其中先执行确定性检查，再执行同上下文 AI Review；
2. 人工 Review，并批准精确的候选快照；
3. 显式发布授权 / 操作。

较高的综合评分不能覆盖关键事实错误或证据缺失。AI Review PASS 不等于人工批准；批准也不等于发布。

## 2. 独立的状态域

不得混用 Claim status、Evidence status、Change status、AI Review decision、Human decision 和 Publication status。它们的规范值及转换规则定义在 docs/state-machine.md。

## 3. 门禁结论

- PASS：不存在 BLOCKER 或 MAJOR 问题；证据和范围充分；可以进入人工审核。
- REVISE：仍存在可修复的事实、证据、完整性或一致性问题。
- REJECT：存在根本性缺乏支撑的架构结论、伪造证据，或反复 / 严重的不准确内容，候选不适合接受。

PASS 不等于 approved 或 published。必需检查如果没有运行，其状态是 NOT RUN，会阻止流程继续；绝不能报告为 PASS。

## 4. 审核维度

| 维度 | 建议权重 |
|---|---:|
| 事实正确性 | 30% |
| 证据可追溯性 | 25% |
| 完整性 | 20% |
| 跨页面一致性 | 15% |
| 清晰度 | 10% |

事实正确性或证据可追溯性方面的关键问题，无论评分多少都会阻止 PASS。完整性根据声明的 Source / Profile / 任务范围和验收标准评估，而不是根据所有可选实体类型或模板标题评估。

## 5. 统一 Lint 门禁

面向用户的 Lint 门禁是一次 wiki-lint 调用，内部包含两个按顺序执行的阶段：确定性结构 / 溯源检查和 AI Review。确定性阶段仅执行可重复的结构与溯源检查：

- 必需文件、元数据、稳定 ID 和 Schema；
- Source Manifest 和精确的不可变 Revision；
- Source 身份、版本和声明范围；
- Claim-Evidence 引用，以及宿主能够验证时的 Locator 解析；
- Map 条目覆盖、字段一致性与已声明依赖引用；
- 内部链接和关系类型；
- 已声明的 Claim / Evidence 状态和枚举约束；
- 按明确规则执行的敏感信息扫描；
- docs/wiki-maintenance.md 定义的 Wiki 本地维护指令、索引覆盖 / 状态、上下文链接、只追加日志完整性和 Query capture 溯源。管理文件不需要伪造 Claims。

确定性 Lint 结果为 PASS / FAIL / PARTIAL。每项确定性检查的结果为 PASS / FAIL / PARTIAL / NOT RUN，并记录范围和原因。确定性检查 PASS 后，同一次 Skill 调用自动执行 AI Review。只有确定性检查通过且 AI Review 完成并返回 PASS，统一质量门禁才是 PASS。不存在强制实体清单或逐实体页面覆盖门禁。必需检查 NOT RUN 会阻止流程继续。

任何依赖冻结快照的门禁执行前，都必须依据 docs/snapshot-binding.md 验证绑定。必需绑定损坏 / 缺失时，应阻止流程前进，不得接受其他快照作为替代。发布和重试还必须遵循 docs/publication-recovery.md；仅凭标签不能证明操作已完成。

## 6. Lint 内部的 AI Review 阶段

确定性 Lint PASS 后，wiki-lint **必须**在当前 Agent 上下文中自动执行 AI Review。Agent 必须重新打开候选内容和固定版本的来源证据，而不是依赖生成阶段的结论。

不要求 Subagent 或第二个对话。这是同上下文自审，不是独立验证；统一 Lint Report 必须披露这一限制。如果该阶段未执行或结果无效，应将执行状态记录为 NOT_RUN / INVALID，不得进入人工批准。

当前 Agent 必须：

- 获取精确来源版本、相关来源摘录、候选页面、Claim-Evidence 映射、Page-Source Map 和此前的问题；
- 枚举重要 Claims，核对原文是否支持精确措辞、范围与强度，检查跨页面语义一致性；
- 检查 Source / Profile 范围、相关领域边界、接口方向、关系类型、生命周期、失败路径、安全性和部署情况（适用时）；
- 质疑 always、never、all platforms、required 和 guaranteed 等宽泛表述；
- 判断是否遗漏重要依赖、流程或导航，检查索引摘要的语义准确性及敏感信息的上下文；
- 报告精确的 Claim、Evidence、问题、严重级别和修正建议。

审核由当前 Agent 自己执行。它必须重新打开精确候选和来源快照，将统一 Lint Report 绑定到这些版本，并声明 Review 与生成共享上下文。参见 docs/ai-review-execution.md 和 references/ai-review-checklist.md。

## 7. 严重级别

- BLOCKER：伪造来源 / Revision、重要架构事实错误、不安全的安全性结论，或没有依据的运行时关系。
- MAJOR：重要 Claim 缺少证据、配置范围错误、相对于声明问题和任务验收标准遗漏重要生命周期 / 接口内容，或混淆构建行为与运行时行为。
- MINOR：细节不完整、Locator 较弱、小范围不一致或措辞不清。
- INFO：可选改进或后续调查。

BLOCKER 或 MAJOR 问题禁止 PASS。豁免不能覆盖伪造证据、BLOCKER，或未执行的强制检查。

## 8. 基于风险的升级与批量审核

遵循 docs/human-escalation-policy.md。

- Human-in-the-loop 用于重要工程决策和治理，而不是人工验证每条生成记录。
- 确定性检查验证可重复事实；生成 Skill 解决可修复问题；AI Review 阶段质疑重要语义 Claim。
- 不要要求逐页、逐 Claim、逐来源单元或逐关系确认。
- 有效的 Unknown / unresolved 项不自动构成阻断。只有当它影响声明的验收标准，或重要的归属、生命周期、接口、安全、并发或历史决策时，才升级处理。
- 将真正需要人工回答的问题合并到一份 Human Review Summary 中。人工批准是针对精确且不可变的 Change Set 作出的一次决策，而不是一系列逐条批准。
- 人工审核者可以访问完整 Diff 和证据包，但应将详细检查集中在升级 / 高影响项目上；常规机械检查依赖已通过的门禁。
- 人工批准时不得遗留未解决的 BLOCKER / MAJOR 问题。非阻断 Unknown 只有作为明确披露的限制才能被接受；绝不能重新标记为 verified。

## 9. 人工批准

人工决策为 approve / request_changes / reject。在提交给人工审核者之前，使用 references/human-review-summary-template.md 准备审核包。

人工审核者必须检查精确的 Wiki Diff 和变更页面范围、Source Manifest 和相关来源版本、统一 Lint Report（包括确定性检查和 AI Review 部分）、汇总后的人工决策事项，以及已披露的限制 / 豁免。完整的 Claim-Evidence 和来源记录必须可供进一步检查。人工审核者不需要手动重新验证每一个已通过确定性检查和 AI Review 的常规来源 Locator、来源单元或关系。

批准**必须**绑定候选 Wiki commit 或 diff 摘要、基础 commit、变更页面范围、Source Manifest 版本 / 摘要、相关来源版本，以及统一 Lint Report ID / 摘要。任何实质性变化都会使批准失效。完整规则和决策记录见 docs/human-review.md 与 references/human-decision-template.md。

## 10. 发布

只有人工可以授权发布 / 合并。发布记录将生成的 Wiki commit 关联到批准决策。没有明确授权，不得 push、merge 或 publish。如果已发布变更存在错误，应创建修正变更或 revert commit；不得改写已发布历史。

## 11. 必需报告

每次运行都应根据适用阶段保存对应的 Init Report、Ingest Analysis Plan 或 Update Report；保存一份包含确定性检查和 AI Review 结果的统一 Lint Report；适用门禁时还要保存人工决策记录。Analysis Plan 同时承担 Ingest 任务登记、运行摘要和续接记录；不要另建 Ingestion Report。跨来源综合记录在相关 Ingest 任务和 Analysis Plan 中。报告必须包含精确来源版本、范围、未运行的检查、限制、发现和恢复操作。

编排方依据 docs/wiki-maintenance.md 记录观察到的 Lint 事件。Lint 保持只读；候选冻结后生成的报告 / 事件不得修改已审核快照。必须明确报告其持久化位置或延后状态。

模板：

- references/init-report-template.md
- references/update-report-template.md
- references/lint-report-template.md
- references/analysis-plan-template.md
- references/human-review-summary-template.md
- references/human-decision-template.md
