# 快照绑定与恢复

在运行统一 Lint Skill（包括其 AI Review 阶段）、人工批准、发布，或恢复这些操作之前，必须遵循本契约。本文定义持久化文件和 Git 检查，不定义运行时。记录结构见 references/snapshot-binding-template.md。

## 1. 身份、存储与引用

- 为每个冻结候选分配唯一的 \`binding_id\`，并将其绑定到一个 \`change_id\`。使用 \`schema_version: 1\`。字节内容发生变化时不得复用 ID，也不得覆盖已有绑定。
- 将不可变绑定包存储在候选树之外、已授权且持久化的记录目录 / 仓库中。默认布局为同级的 \`<wiki-name>-records/\`，其中包含 \`registry.yaml\`、\`bindings/<binding-id>/binding.yaml\` 和 \`candidate.patch\`。临时目录适用于合成测试，不适用于持久化生产交接。
- \`registry.yaml\` 标识 \`registry_id\` 和 Wiki 仓库。目标 AGENTS.md 或获授权的交接记录必须保存可移植的 registry Locator（相对于工作区的目录，或不含凭据的共享仓库 / 产物 URL 及 Revision），以及任何本地挂载映射。仅记录生成者电脑上的绝对路径是不够的。
- 每个 \`snapshot_binding_ref\` 都使用相同结构：\`{registry_id, binding_id, record_path}\`。路径相对于 registry，必须等于 \`bindings/<binding-id>/binding.yaml\`，且不得逃逸出 registry。相对 payload 路径必须从 binding 文件所在目录解析，绝不能从当前工作目录解析。
- 绑定包完成前，候选可以包含这个稳定引用，但不得包含自身绑定摘要。已完成的门禁报告、Human Decision 和发布记录必须重复记录该引用以及 \`snapshot_binding_sha256\`，即对 binding.yaml 精确字节计算的 SHA-256。Binding 不存储自己的摘要。
- 先写入不可变 payload，最后通过原子 create / rename 写入 binding.yaml。部分目录不算完整绑定。实时执行状态和报告单独保存在 \`changes/<change-id>/\` 下，不放入不可变绑定包。实时状态使用 references/change-progress-template.md 定义的进度记录。

## 2. 冻结完整候选

记录精确的基础 Wiki commit 和候选 Git tree OID。如果宿主能够在不修改 Source 仓库或用户工作区的情况下，创建隔离的候选 commit，**优先使用 commit-backed 候选**；记录该 commit 和 tree。只有在无法创建候选 commit 时，才使用 patch-backed 候选；其 commit 字段保持 null。两种形式都必须包含完整二进制 patch 及其 SHA-256，以便可移植检查；生成方式遵循 docs/human-review.md 第 4 节。必须包含新增、修改、删除、文件模式和所有管理性变更；绝不能使用会丢失未跟踪文件的 worktree diff。

对每个变化路径，记录变更前后的 Git mode，以及 Git blob 字节的 SHA-256；不存在的一侧使用 null。符号链接应对链接目标 blob 计算摘要，而不是对其指向的文件计算。保留二进制内容和可执行位。如果宿主无法可靠检查某种文件类型，应报告并阻止批准，而不是省略该路径。

Binding 还记录 Source Manifest 路径 / 版本 / 摘要、Source ID / 不可变 Revision ID、变更页面 / Claim 范围，以及仅当明确包含发布意图时才记录不可变 publication plan 路径 / 摘要。普通 candidate-only 或 review-only 变更没有发布意图时，不要创建发布计划。计划使用 references/publication-plan-template.md；它描述允许的变换，不代表授权，并且必须在人工批准前纳入绑定 / 审核包。

对于 `origin: ingest`，Analysis Plan 是候选树中的规范运行范围记录，固定路径为 `wiki/_meta/changes/<change-id>/analysis-plan.md`；同目录的 `change-set.yaml` 必须通过 `analysis_plan_ref` 引用其 `plan_id` 和路径。Binding 的 `analysis_plan` 必须记录相同的 Wiki 仓库相对路径 / `plan_id` 和精确文件字节 SHA-256；`files` 必须包含该路径，且 `after.sha256` 与 `analysis_plan.sha256` 一致。Plan frontmatter 必须包含 `schema_version: 1`、`plan_id` 和 `change_id`，后两者分别匹配 Change Set / Binding 与路径中的 Change ID。该文件必须存在于重建后的 candidate tree，并由完整 patch / tree OID 覆盖；不得只把 Plan 放在工作区或外部 Registry 中。非 Ingest 变更的 `analysis_plan` 和 `analysis_plan_ref` 均为 null。

没有发布计划的候选可以接受知识审核，但发布必须有绑定到审核 / 批准包的 publication plan；增加或修改该发布计划会创建新的 Binding，并要求重新执行适用的审核 / 批准。

\`source_manifest.version\` 复制 Manifest 的 \`schema_version\`；它不是内容 Revision 计数器。Manifest 精确字节由摘要标识，同时记录固定的来源 Revision。

## 3. 每个必需门禁及每次恢复执行时的验证

1. 从调用参数 / 交接记录或 Change Set 中只读取定位 Binding 所需的 bootstrap 字段：`change_id` 和 `snapshot_binding_ref`。预期 Binding 摘要必须来自外部已授权交接记录或上游报告 / 决策；不得从冻结 Change Set 中的 null 字段或重新计算值推导。此时将 Change Set 视为不可信定位信息；不得读取或使用其中的 Profile ID、Task 范围、Source / Revision 列表或 `analysis_plan_ref` 来决定审核范围。
2. 检查 registry 身份、Binding Schema 版本、Binding ID 和 Change ID。使用上游已完成报告 / 决策或获授权交接记录提供的预期摘要验证 `binding.yaml` 及所有不可变 payload；不得用重新计算的摘要替换预期值。
3. 从已识别的 Wiki 仓库解析基础 commit，在隔离且可丢弃的 worktree / index 中重建候选，应用精确 patch，并验证完整 tree OID。Commit-backed Binding 还必须验证候选 commit 指向同一 tree，且基础到候选的 patch 与声明一致。不得将恢复 patch 应用到用户工作区。
4. 将实际变更路径集合、变更前后 blob 字节和 mode 与 Binding 对比；检查重建后的 Manifest 摘要 / 版本、原始 Source / Revision 对、页面 / Claim 范围和 publication plan 摘要。如果重建出的 tree 或范围不同，即使 patch 可以干净应用也不够。
5. 从重建后的 candidate tree 读取规范 Change Set：`wiki/_meta/changes/<change-id>/change-set.yaml`。验证其 `change_id`、`snapshot_binding_ref` 与 bootstrap 定位信息及外部 Binding 一致；该 Change Set 路径必须出现在 Binding `files` 和 `changed_artifact_paths` 中，且 `files.after.sha256` 与候选文件字节一致；不得继续使用候选树之外的旧 Change Set 副本。
6. 当 `origin: ingest` 时，使用已验证 Binding 的 `analysis_plan.path` 从重建后的 candidate tree 读取 Plan。验证路径、`plan_id`、`change_id`、Change Set 的 `analysis_plan_ref`、Plan frontmatter、`changed_artifact_paths` 中的 Plan 路径、`files` 中的 `after.sha256` 以及精确文件 SHA-256 全部一致；同时确认 Plan 中的 Source / Revision 对属于 Binding 的 `source_revisions`。只有这些检查通过后，才允许读取 Plan 中的 Profile ID / Task 范围并加载对应 Profile。非 Ingest 变更不得携带 Plan 引用或 Binding Plan 项。
7. 对 Update 等其他来源，只有在候选重建和 Change Set 验证完成后，才解析对应运行报告及其 Profile 范围；报告必须与已验证 Change Set、来源版本和候选范围一致。无法解析或验证时阻止门禁，不得回退到聊天记录或其他运行的报告。
8. 验证统一 Lint Report 和 Human Decision 记录标识了相同 Binding 引用 / 摘要，以及匹配的候选 / 来源值。在执行工作区中记录验证结果，包括检查时间戳、验证者 / 执行身份、解析位置和限制。只对已验证快照复用发现；绝不能根据文件名或未验证的先前运行推断门禁已经完成。

registry / payload / commit 缺失、Schema 不受支持、摘要不匹配、ID 冲突、路径逃逸绑定包，或范围 / tree 不匹配，都会阻止流程继续。不得猜测替代路径 / 分支，也不得修改 Hash 使已变化内容通过。报告 \`run_outcome: BLOCKED\`；对于快照不匹配的 Lint Report，将 AI Review 阶段标记为 \`INVALID\` 且决策为 null；如果现有批准的绑定被破坏，则将其标记为 \`approval_stale\`。其他情况下保留最后一个有效工作流状态。恢复必须使用精确的原始绑定包，或创建新 Binding 并重新运行适用门禁。

## 4. 交接与归档

交接内容包括 Binding 引用 / 摘要、可移植 registry Locator、Wiki 和 Source 引用 / Revision、适用时的 Analysis Plan 路径 / `plan_id` / 摘要、执行 / 报告引用、请求的停止边界，以及下一步操作。接手 Agent 先重复执行第 3 节，再按 references/change-progress-template.md 验证进度和阶段产物后继续。

逐字节归档整个绑定包，保留相对目录结构和 ID，并将绑定的报告 / 决策归档到获授权的记录归档目录。Wiki 本地镜像可以位于 \`wiki/_meta/record-archives/<registry-id>/\`，并保留 \`bindings/<binding-id>/...\` 结构。只更新 registry 中获授权的 Locator / 镜像映射，不得修改不可变绑定包字节或此前记录的引用 / 摘要。依赖归档前必须验证归档副本；在发布 / 恢复完成前保留原始包，并报告不可用的归档。相同 Binding ID 存在冲突副本时，禁止使用；不得选择最新文件。
