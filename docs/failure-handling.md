# 失败处理与恢复

## 1. 通用原则

失败必须可见、范围明确且能够恢复。不得静默跳过 Source、Evidence 检查、审核门禁或人工决策。每份失败报告都必须记录触发原因、受影响范围、状态变化、禁止执行的操作、面向用户的输出以及恢复路径。

某个已选来源范围发生失败时，可以继续处理相互独立的范围，但**不得**因此将整体结果隐藏为 PASS。必需范围未完成时，运行结果应为 \`PARTIAL\` 或 \`BLOCKED\`。

## 2. 来源清单与映射

| 场景 / 触发条件 | 状态与允许行为 | 禁止行为 | 输出与恢复 |
|---|---|---|---|
| 可选 Git submodule 尚未初始化 | 如果该 submodule 属于选定范围，将该来源范围标记为 \`inaccessible\` / 清单状态标记为 \`partial\`；继续处理独立范围 | 不得推断其文件、内容或 commit | 报告路径和预期固定 SHA；请用户初始化它，或排除该范围 |
| Source 无法访问 / 权限被拒绝 | 将受影响 Source 标记为 blocked；只保留已知元数据 | 不得替换为名称相似的来源或其他 Revision | 报告 Source ID / 引用和权限错误；恢复访问后才可重试 |
| 已检出的 commit 与声明的 submodule pin 不同 | 将该 submodule 来源快照标记为不一致；阻止分析该来源范围 | 不得静默分析 HEAD，却声称它代表声明的 pin | 报告预期和实际完整 SHA；恢复 pin，或明确授权使用新的快照 |
| filesystem 来源清单 / 字节不一致或历史文件无法复核 | 停止受影响来源范围的证据核验 | 不回退到最新内容或伪造版本；不得 Lint PASS | 记录不匹配 / 不可访问，重新建立当前版本或使用获授权的精确历史副本，见 docs/filesystem-source.md |
| Git Source 的受跟踪工作区不干净 | 阻止该 Git Source 的 Ingest，因为其内容无法绑定到固定 commit | 不得将未提交内容引用为 Manifest Revision 的证据，也不得信任其 Discovery Snapshot | 报告修改路径 / 状态；要求干净检出，或明确授权新的 Git Revision 快照 |
| 可选 Module / Component 边界不清楚 | 将拟议分组保持为 \`candidate\` 或 \`unknown\`；继续独立的 Source 分析 | 不得编造归属关系或运行时边界 | 记录不同解释和来源缺口；只有当区别会实质影响请求答案时才升级处理 |
| 未检查构建 / 配置变体 | 将 Claim 限定为已检查变体，或标记为 \`unknown\` | 不得将一个变体的结论泛化到所有构建或部署 | 记录实际检查的精确变体，以及仍未验证的内容 |

## 3. 证据与生成

| 场景 / 触发条件 | 状态与允许行为 | 禁止行为 | 输出与恢复 |
|---|---|---|---|
| Evidence Locator 无法解析 | Evidence 标记为 \`unverified\` 或 \`inaccessible\`；对应 Claim 不得标记为 verified | 不得编造行号或静默引用相邻来源单元 | 报告 Source ID、Revision ID 和 Locator；通过对应 Adapter 重新打开精确固定版本 |
| 来源证据冲突 | Evidence 标记为 \`conflicting\`；Claim 标记为 \`contradicted\` 或 \`unknown\` | 不得在没有理由的情况下选择更方便的来源 | 列出双方 Source ID、Revision、范围和未解决的解释；请求工程决策 |
| 只找到接口的一端 | 将接口 / 关系标记为 candidate 或 unknown | 不得断言已确认的提供方-消费者行为或方向 | 报告已检查的一端和缺失的另一端；继续检查其他仓库 / 配置 |
| 关系方向不清楚 | 保持关系未验证 | 不得仅凭命名反转或推断方向 | 记录候选端点和所需证据 |
| 生成过程被中断 | 候选保持 \`draft\`；保留已完成的规范输出，并更新 Analysis Plan 任务状态 | 不得将部分页面标记为 accepted，也不得推断未保存的工作已完成 | 只有在需要保留尚未进入规范输出的发现时，才保存可选的部分 Task Record；在 Analysis Plan 运行摘要中记录下一步 |
| 部分选定来源范围失败 | 将受影响的多来源运行标记为 \`PARTIAL\`；继续独立范围 | 不得声称已完成所选来源之间的完整综合 | 列出成功、失败和跳过的范围；重试失败范围，或缩小声明范围 |
| 检测到敏感信息 | 对内容脱敏；Evidence 可以标记为 redacted；停止复制受影响摘录 | 绝不得将凭据、Token、私钥或敏感载荷写入 Wiki / 报告 | 报告 Locator 和脱敏原因，不暴露具体值；遵循项目秘密信息处理流程 |
| 上下文压力接近宿主限制 | 停止扩大范围；完成一个可以安全结束的逻辑单元，并更新其 Analysis Plan 状态 | 不得把自动压缩当作无损记忆；不得继续加载无关文件 | 只有当已验证发现无法从规范输出中恢复时，才保存部分 Task Record；在 Analysis Plan 运行摘要中记录下一步 |
| 上下文耗尽，任务尚未完成 | 将唯一任务状态设为 \`partial\` 或 \`blocked\`；保留已验证发现和未解决问题 | 不得将任务或声明范围标记为完成；不得依靠记忆重建缺失细节 | 更新 Analysis Plan；只有规范输出无法保留续接所需内容时才保存部分 Task Record |
| 工具输出被截断 | 将受影响的检查标记为不完整，并重新获取精确缺失范围 | 不得将截断输出引用为完整证据 | 记录路径 / 范围，并使用更小的定向读取重试；解决前将依赖它的 Claims 保持为 unknown |
| Analysis Task 扩展为多个独立关注点 | 停止扩大范围，创建目标和依赖明确的后续任务 | 不得继续扩大单个任务，也不得按每个来源文件创建任务 | 更新 Analysis Plan；保留原任务的 complete / partial 状态和输出引用 |
| Ingest 被中断 | 后续从 Analysis Plan 任务状态和规范输出继续；先验证来源版本和 Wiki 基础版本 | 不得假设进行中的任务已经完成；默认不重新运行所有已完成任务 | 仅在被引用时读取可选的部分 Task Record；从来源重建缺失发现，并将不确定任务标记为 partial |
| Ingest 期间来源版本发生变化 | 将受影响的 Analysis Plan 任务，以及绑定到变化路径 / Revision 的 Evidence 标记为 stale；在合并不同版本的发现前重新验证 | 不得把来自不同 Revision 的发现描述成同一个一致快照 | 在获得授权后刷新 Source Manifest，重新规划受影响任务，并记录新旧不可变 Revision ID |

## 4. 质量门禁与审核

| 场景 / 触发条件 | 状态与允许行为 | 禁止行为 | 输出与恢复 |
|---|---|---|---|
| Lint 发现阻断性的结构 / 溯源错误 | Change 进入 \`lint_failed\`；修复后重新运行 | 不得绕过 Lint 直接进入人工批准 | 报告精确路径 / 位置；返回 draft |
| Lint 无法执行必需检查 | Lint 结果为 \`PARTIAL\` / 检查状态为 \`NOT RUN\`；不得进入 \`pending_llm_review\`；Change Status 保持 \`draft\`（如果已有阻断问题则为 \`lint_failed\`）；Run outcome 为 \`PARTIAL\` 或 \`BLOCKED\` | 不得将不可用检查转换为 PASS，也不得把 \`BLOCKED\` 写入 Change Status | 记录能力限制；恢复能力，或在该检查确实不属于范围时取得明确的范围决策 |
| Lint 内部的 AI Review 阶段未执行 | 统一 Lint Report 记录 Review execution 为 \`NOT_RUN\`；Review decision 为 null；Change Status 保持 \`pending_llm_review\`；Run outcome 为 \`BLOCKED\` | 不得声称整体 PASS，也不得进入人工批准 | 重新运行 wiki-lint，并在当前 Agent 上下文中完成 AI Review 阶段 |
| 统一 Lint Report 中的 AI Review 章节与候选 / 来源 Revision 不匹配 | Review execution status 为 \`INVALID\`；Review decision 为 null；Change Status 保持 \`pending_llm_review\`；Run outcome 为 \`BLOCKED\` | 不得将该结果复用于另一个候选 / 来源快照 | 重新打开精确候选和固定来源，然后重新运行完整 Lint Skill |
| AI Review 阶段返回 REVISE | Change 进入 \`llm_changes_requested\` | 不得进入人工批准 | 保留统一 Lint Report；修复问题；重新运行完整 Lint Skill |
| AI Review 阶段返回 REJECT | Change 进入 \`rejected\` | 不得将同一个候选重新标记为 PASS | 保留统一 Lint Report；新一轮尝试必须使用新的 change ID |
| 存在 BLOCKER 或 MAJOR 问题 | 禁止 PASS | 不得用数值评分或豁免覆盖问题 | 解决问题或拒绝候选 |
| 人工要求修改 | Change 进入 \`human_changes_requested\`；确认后再回到 draft | 不得发布，也不得复用此前批准 | 记录可执行的修改要求；重新运行受影响门禁并取得新决策 |
| 人工拒绝 | Change 进入终态 \`rejected\` | 不得静默重新打开或删除历史 | 保留决策；实质性的新尝试应创建关联的新 change ID |

## 5. 批准、更新与发布

| 场景 / 触发条件 | 状态与允许行为 | 禁止行为 | 输出与恢复 |
|---|---|---|---|
| 批准后 Wiki Diff 发生变化 | 标记为 \`approval_stale\` | 不得复用原批准 | 重新计算 diff 摘要；重新运行受影响门禁并取得新批准 |
| 审核期间相关来源 Revision 发生变化 | 将受影响 Claims / Evidence 标记为 stale；如果已批准，也将批准标记为 stale | 不得基于混合来源快照发布 | 刷新 Manifest，重新验证受影响 Claims，重新运行门禁 |
| 无关来源 Revision 发生变化 | 执行依赖影响评估 | 未检查范围前，不得直接使批准失效或保留批准 | 记录依赖未受影响的证明；否则保守地使批准失效 |
| AI 更新与人工编辑冲突 | 暂停受影响页面并报告冲突 | 不得覆盖或丢弃人工文本 | 提供三方合并提案；由人工解决；新 Diff 必须通过门禁 |
| 拟议删除页面 | 保留当前页面为 accepted，并在 draft Change Set 中表示拟议删除 | 不得自动删除已接受知识 | 展示引用、依赖页面、来源理由，以及供人工决策的迁移 / 重定向提案 |
| Evidence 变为 stale | 将 Evidence 及其依赖 Claims / 页面标记为 stale | 不得将过期 Claim 作为当前事实展示 | 执行影响分析并重新验证 |
| Query 发现 draft / 未审核内容 | 默认排除；必要时可以报告知识缺口 | 不得将其作为已接受事实回答 | 默认只查询已发布知识；指出缺失 / 未知证据 |
| Query 发现 stale 或 contradicted Claim | 不得将其作为不加限定的事实答案；有用时披露状态 | 不得静默将其作为当前 verified 知识使用 | 引用其状态，并建议重新验证 |
| 发布操作失败 | 已批准的变更保持未发布；记录失败 | 不得声称已发布 | 检查当前分支和批准绑定后才能重试 |
| 已发布内容后来被发现错误 | 创建修正变更或 revert commit | 不得改写已发布历史 | 保留审计链，并执行正常质量 / 批准门禁 |

## 6. Run outcome

绑定和发布恢复失败遵循 docs/snapshot-binding.md 与 docs/publication-recovery.md。记录缺失 / 损坏或 patch 被修改时，必须阻止自动续接；不得刷新预期 Hash，也不得将批准复用于不同快照。发布中断时，执行操作前必须检查已准备 / 已观察到的 commit ID 和实际目标；复用原始 publication / event ID，禁止不完整的新知识，并且绝不能仅因为缺少最后一次命令响应 / 检查点就重复执行纳入操作。

维护相关恢复遵循 docs/wiki-maintenance.md。索引缺失 / 不完整时，可以采用明确披露的只读发现回退方式，但在新的知识变更通过必需维护检查前，必须修复索引。发生冲突时保留现有 AGENTS.md 和日志历史。如果无法定位完整工作流包，则只读问题遵循 Wiki 本地规则；在修改知识前报告缺失依赖。如果日志写入未经授权，或会修改冻结快照，则返回 / 延后该事件并报告持久化状态；绝不伪造已保存事件，也不得静默修改已批准内容。

整体运行结果使用一个独立于 Change Set 状态的字段：

- \`PASS\`：所有必需范围内工作和检查均已完成，且不存在阻断问题。
- \`PARTIAL\`：部分独立范围或可选检查未能完成；限制已明确说明。
- \`BLOCKED\`：必需前置条件或质量门禁阻止安全继续。Change Set 保留当前规范状态；如果是确定性 Lint 之后 AI Review 阶段受阻，则为 \`pending_llm_review\`。
- \`FAIL\`：必需的确定性检查发现尚未解决的违规，或 AI Review 阶段对候选返回 REVISE / REJECT。

\`BLOCKED\` 不是 Change Set 状态、Review execution status 或 AI Review decision。\`PARTIAL\` 或 \`BLOCKED\` 运行不得创建已接受的 Wiki 知识。仅仅缺少可选分析工具，不会使原本完整的来源理解任务失败。

## 7. 来源调查限制

- **Source / Revision 不匹配：** 在 Adapter 解析出 Source Manifest 中记录的精确版本前，停止检查受影响的 Source。对于 Git，验证检出内容与完整 commit SHA 一致。
- **必需来源、配置或测试无法访问：** 只将受影响发现 / 任务标记为 unknown 或 partial；继续处理独立的有界任务。
- **Module / Component 边界或符号身份存在歧义：** 保留 candidate / ambiguous 状态和相互竞争的证据；不得强行分组或合并身份。
- **调用目标无法解析：** 将调用点保留为 unresolved；不得根据相同名称或注释推断被调用方。
- **存在不支持的语言结构、宏、条件编译、生成代码、虚函数分派、回调或函数指针：** 记录限制，并将未验证关系保持为 unknown / unresolved。
- **来源 Locator 无法在固定 Revision ID 上重新打开：** 不得将相关事实提升为 verified。
- **未检查配置 / 变体：** 不得将发现泛化到未检查变体；保持为 unknown。
- **图示证据不足：** 省略图示，或将其标记为 candidate 并明确列出缺口。静态调用关系不能证明运行时顺序。
