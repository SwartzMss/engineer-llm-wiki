# 人工审核、批准与发布

## 1. 职责边界

不同质量门禁承担不同职责。一次 wiki-lint 调用包含确定性检查和同上下文 AI Review 阶段；这是自我审核，不是独立验证：

| 门禁 | 负责方 | 职责 | 能否批准发布？ |
|---|---|---|---|
| 统一 Lint | wiki-lint / 当前 Agent | 确定性结构 / 溯源检查，以及 AI 语义审核 | 否 |
| Human Review | 获授权的人工审核者 | 判断工程正确性、实用性、未解决风险和精确拟议 Diff | 可以，但仅适用于已审核快照 |

统一 Lint Report 中记录的 AI Review PASS 不是人工批准。人工批准不能豁免缺失的必需证据，也不能豁免被跳过的 AI Review 阶段。当前 Agent 必须完成该阶段，并披露它与生成过程共享上下文。如果未执行，则将 Review execution status 设置为 NOT_RUN，Review decision 保持 null，Change Status 保持 pending_llm_review，Run outcome 设置为 BLOCKED；不得将候选提交人工批准。

## 2. 必需审核包

人工审核前，使用 references/human-review-summary-template.md 提交一份不可变候选包。它必须包含：

- change ID 和变更目的；
- 基础 Wiki commit 和候选 Wiki commit，或精确 patch 摘要；
- 变更页面列表和 page ID；
- Source Manifest 版本 / 摘要；
- 相关 Source ID 和不可变 Revision ID；
- 所有重要变更 Claim 对应的 Claim-Evidence 映射和 Page-Source Map 条目，并可进一步检查；
- Lint 报告、阻断性问题和无法执行的检查；
- 统一 Lint Report 中的 AI Review 发现及其处理结果；
- 真正需要人工决策的汇总清单，包含影响、证据和安全回退方案；
- 非阻断 Unknown、未解决关系、过期证据、矛盾和明确排除的范围；
- 下游依赖页面的影响分析；
- 此前的人工决策和修改请求处理结果（如有）；
- 管理性变更（入口指令、索引和冻结前日志事件）、适用时的 Query capture 来源，以及预期发布元数据转换。索引摘要不得在发布前提升候选内容的可见状态。
- 按页面列出 Page-Source Map `content_status` 的精确变更，并纳入审核过的发布计划。最终化时必须与页面 / Change / 索引状态一起原子更新，同时保留所有知识和依赖字段；页面与 Map 状态不一致时阻止完成。

精确 Diff 和支撑证据必须可访问。摘要只是导航和决策辅助，不是绑定候选的替代品。

## 3. 批量审核，不逐项确认

人工批准针对精确且不可变的 Change Set 执行一次。不得要求逐个批准每个页面、Claim、Module、Component、Function 或 Relation。

审核者应当：

- 在 Change Set 层面审核精确 Diff 和变更页面范围；
- 将详细来源 / 证据检查集中在已升级或高影响决策、重要矛盾和此前未解决问题上；
- 使用统一 Lint Report 中的确定性检查和 AI Review 部分处理常规机械检查和语义检查；
- 审核汇总后的 Unknown 和限制，判断它们是否违反声明的验收标准；
- 对绑定的 Change Set 作出一次 approve、request_changes 或 reject 决策。

通过确定性验证的常规来源发现和 Locator 不需要人工重新确认。非阻断 Unknown 可以继续保持 Unknown；不要求人工凭空创造或解决答案。如果没有提供必需决策，应将受影响事项保留为 candidate / unknown，并仅限制依赖该事项的范围。不得反复询问相同的非阻断确认。

升级条件和无需升级的情况遵循 docs/human-escalation-policy.md。

## 4. 人工决策

### Approve

只有当审核者检查过精确 Diff 和审核包、所有必需门禁都已通过，并且剩余限制均已明确接受时，才使用 approve。

记录 docs/state-machine.md 定义的批准绑定。批准只适用于该精确快照和范围。

### Request Changes

当候选内容可能被接受，但仍需要修正或补充证据时，使用 request_changes。

决策记录**必须**包含可执行的问题、受影响页面 / Claims、预期修正，以及是否需要重新调查来源。将 Change Set 退回 \`draft\`；保留修改请求和此前报告。完成修改后，针对影响范围重新运行完整 Lint Skill，并请求新的人工决策。

### Reject

当候选不适合接受、底层分析不可靠，或拟议范围不应被接受时，使用 reject。

被拒绝的候选是不可变审计历史。不得静默重新打开或改写它。实质性的新尝试必须创建新的 change ID，并关联到被拒绝的前序变更。

## 5. 批准绑定

规范格式、持久化登记、引用、逐门禁验证和归档规则，定义在 docs/snapshot-binding.md 与 references/snapshot-binding-template.md 中。它们同时适用于 commit-backed 和 patch-backed 候选。

执行 Lint Skill、人工批准或发布前，必须解析并验证精确绑定；绑定缺失 / 损坏时阻止这些门禁。

人工批准记录**必须**包含：

- \`human_decision_id\`
- \`change_id\`
- \`snapshot_binding_ref\` 和外部记录的 \`snapshot_binding_sha256\`
- \`decision\`
- \`reviewer\`（按项目配置的人类身份）
- \`timestamp\`
- \`base_wiki_commit\`
- \`candidate_wiki_commit\` 或 \`diff_digest\`
- \`changed_page_ids\`
- \`source_manifest_version\` 和 \`source_manifest_digest\`
- 相关 \`source_revisions\`（Source ID 和不可变 Revision ID）
- \`lint_report_id\` 和 \`lint_report_digest\`，指向同时包含确定性检查和 AI Review 结果的统一报告
- \`comments\`
- \`waivers\`，在适用时包含明确理由、范围和失效 / 重新验证条件

豁免不能覆盖伪造证据、BLOCKER，或未执行的强制门禁。

为保证绑定可复现，按以下规则计算：

- \`source_manifest_digest\`：对已提交的 \`wiki/_meta/source-manifest.yaml\` 的精确 UTF-8 字节（LF 换行）计算 SHA-256。
- \`diff_digest\`：对以下命令的精确输出字节计算 SHA-256：\`git diff --binary --no-ext-diff --no-renames <base_wiki_commit> <candidate_wiki_commit>\`。

Change Set 和 Human Decision 记录必须保存相同的值。

### 未提交候选与绑定存储

对于未提交候选，对冻结候选中的精确 Manifest 字节计算摘要。使用**隔离的临时 Git index**构建相对于基础 commit 的完整二进制 patch：以基础 commit 初始化临时 index，再加入范围内所有新增、修改和删除项。使用该临时 index 生成 \`git diff --cached --binary --no-ext-diff --no-renames <base_wiki_commit>\`，保存精确字节，并使用 SHA-256 计算摘要。不得修改用户的暂存区。遗漏未跟踪文件的普通 worktree diff 不是完整绑定。

将 patch、基础 Revision、patch 摘要、Manifest 摘要、文件范围和来源版本，存储在候选快照**之外的不可变绑定记录**中。候选 Change Set 可以在冻结前通过 \`snapshot_binding_ref\` 指向该记录；其内嵌的 \`candidate_wiki_commit\` 和 \`diff_digest\` 可以保持 null，以避免在自己的输入字节中嵌入自身摘要。Review 和人工决策记录必须引用并重复解析出的绑定值；不得将 null 解释为已证明。没有完整绑定时，允许输出 candidate-only，但不能进入批准 / 发布。

Commit-backed 候选同样遵循外部记录规则：候选内容与报告 / 状态进度是两类不同内容。冻结后，将报告和 Change Set 实时进度写入通过 \`snapshot_binding_ref\` 解析得到的授权登记目录。实时进度按 references/change-progress-template.md 写入。冻结的 draft Change Set 是初始快照，不是可变进度文件。规范的 \`_meta/changes/<change-id>/\` 路径用于归档；只有在不重写已审核快照的前提下才能纳入这些记录。不得将某个 commit 自身的 SHA 或某个 patch 自身的摘要嵌入其冻结内容。

候选内容任何变化都需要新的绑定和重新验证。报告必须标识它审核的是哪个绑定；后续审计 commit 不会静默变成已审核候选。

## 6. 批准失效

出现以下情况时，将 Change Status 设置为 \`approval_stale\`：

- 候选内容、Diff 摘要或候选 commit 发生变化；
- 增加 / 删除变更页面，或审核范围发生变化；
- 相关来源 Revision 或 Evidence Locator 发生变化；
- 相关 Source Manifest 映射发生变化；
- 出现新的矛盾或阻断性问题；
- 基础 Revision 发生变化，并影响已审核结果。

如果只有无关 Source 发生变化，只有在记录了依赖影响评估并证明已批准页面及其来源快照未受影响后，才能保留批准。存在不确定性时，应保守地使批准失效。

不能仅仅因为新 commit 的文本看起来相似，就将批准转移到新 commit。

## 7. AI 编辑与人工编辑

- AI 生成的变更**必须**作为独立 Wiki branch / worktree 上的拟议 Diff 准备。
- 绝不覆盖未提交的人工修改。
- 绝不因为某个人工编写章节没有出现在生成结果中，就丢弃它。
- 应用更新前，对比当前页面与上次已接受的基础版本，识别人工修改。
- 如果 AI 和人工编辑触及同一语义章节或 Claim，应停止自动应用并报告合并冲突。
- 如果编辑互不重叠，可以提出三方合并，但合并后的 Diff 必须作为新候选重新审核。
- 除非人工明确授权替换，否则保留人工措辞和决策。
- 当重要人工编辑会影响后续更新行为时，在 Page-Source Map 或决策历史中记录其来源。

## 8. 发布与回滚

根据 docs/publication-recovery.md，使用不可变计划和持久化外部进度记录执行或恢复发布。记录目标、批准 / 授权，以及副作用前后的已准备和已观察 commit。重试时验证实际 Git 状态，只完成缺失步骤；绝不重复纳入操作或创建重复发布事件。

每个已发布变更都必须携带 \`publication_record_ref\`；Query 在匹配回执完成并通过验证前，必须隐藏对应知识。

批准与发布是两个独立事件。仅仅批准不会启动发布，也不会创建发布进度记录。

- 批准表示人工接受了精确候选。
- 发布表示已获批准的候选被显式纳入已接受的 Wiki 分支。
- 没有针对该操作的明确授权，任何 Skill 都不得 push、merge 或 publish。
- 记录发布 commit，并将其关联到批准决策。
- 只完成审核包中声明且获得发布授权覆盖的管理性转换：页面 / Change 发布状态、对应索引位置 / 状态，以及绑定的决策 / 报告 / 发布记录。保留冻结候选及其绑定；这些转换作为可单独识别的审计变更保留。此授权不允许修改页面正文、Claim / Evidence、来源 Revision、范围或索引摘要措辞。任何此类知识变化都需要新候选和重新审核。如果最终化未完成，应报告发布未完成，而不是将新内容作为已接受知识提供。
- 只有成功后才记录观察到的发布事件。遵循 docs/wiki-maintenance.md，将冻结后的日志 / 报告写入已批准候选之外；绝不能追加事件后，又静默地将已变化的 Diff 当作已批准。
- 如果后来发现已发布变更错误，应创建修正变更或 revert commit。不得改写已发布 Git 历史。
- 只有替代 / revert 已发布，且没有当前 accepted 或 stale 页面版本仍将该 Change Set 作为 owner 时，才将之前的已发布 Change Set 标记为 superseded。部分替代不会使旧 Change Set 失效：其仍拥有的页面继续可查询；只在实际更新的页面上替换 owner。

## 9. 审计保留

保留被拒绝的候选、统一 Lint Report（包括 AI Review 发现）、修改请求决策、批准、豁免和发布记录。不得删除失败历史来让当前 Wiki 看起来干净。所有审计产物都遵循仓库 Private 可见性和秘密信息脱敏规则。
