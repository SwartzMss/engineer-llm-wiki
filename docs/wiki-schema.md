> **范围：** 本文定义通用 Wiki Page 元数据，以及 [Code Knowledge Profile](../profiles/code.md) 的默认页面组织约定。本文不规定其他 Profile 的页面布局；其他 Profile 的页面组织方式应由各自的 Profile 指导定义。共享的 Source Manifest、Evidence 和 Page-Source Map 记录遵循[来源模型](source-model.md)与[Claim / Evidence 模型](claim-evidence-model.md)。

# Wiki 页面 Schema 与 Code Profile 组织方式

## 1. 目的

本文定义最小且稳定的 Page 元数据和映射约定；它不是要求 AI 抽取所有内容的检查清单。页面组织方式由 Profile 决定。以下面向仓库的布局仅适用于选择了 Code Profile 的情况，共享溯源模型仍然与来源类型无关：

- Source Manifest 记录逻辑 Source 身份和实际检查过的精确版本；默认不要求单独创建 Repository Inventory 页面。
- 仓库的 \`overview.md\` 是默认的、人类可阅读的入口页面；其他页面解释该仓库中有价值且与任务相关的部分。
- Claim 记录一条原子化、可审核的事实或推断。
- Evidence 标识支撑或质疑某条 Claim 的精确来源位置。
- Page-Source Map 将知识页面关联到 Adapter 定义的来源 Locator 和不可变版本，以支持增量更新。

不得要求预先声明领域专属实体分类体系或架构层级。只有当仓库内容和用户问题表明某个可选概念确实有用时，才创建它。可选页面使用通用页面元数据和 Evidence 模型；其内容结构应根据实际问题和来源材料推导。不要求提供专用模板。

## 2. 核心知识记录

| 类型 | 标识 | 用途 |
|---|---|---|
| Source | \`source_id\` | Source Manifest 条目，用于标识逻辑来源及其不可变版本 |
| Page | \`page_id\` | 面向当前激活 Profile 的人类可读知识说明；页面组织由 Profile 定义 |
| Claim | \`claim_id\` | 一条原子化、有明确范围且可审核的陈述 |
| Evidence | \`evidence_id\` | 固定版本上的精确来源定位 |

可选扩展：

| 类型 | 创建条件 |
|---|---|
| Module / Component | 稳定的代码边界有助于解释或导航仓库 |
| Interface | 组件或外部系统之间存在值得复用的契约 |
| Workflow | 多步骤生命周期或执行顺序与当前问题相关，且有证据支撑 |
| Configuration Variant | 构建、运行时或部署配置会实质性改变行为或答案 |
| Code Relation | 某种代码关系值得复用或查询 |
| Diagram | 视觉解释能够实质性改善理解，且每条重要边都有证据 |
| Architecture Decision | 已知真实工程决策及其理由 |

目录、构建目标、可执行文件或仓库名称不会自动成为知识实体。一次性细节应作为 Claim 保留在已有页面中。

## 3. 初始化与分析

对于 Code Profile，Init 会在 Source Manifest 和 Initialization Report 中记录来源身份、访问状态、版本及有用的导航提示；Git 来源记录完整 commit SHA 和相关 submodule，普通文件 / 目录记录 SHA-256 清单。它不会创建单独的 Repository Inventory 页面，也不会识别所有运行时组件、模块、函数或关系。

Ingest 应在所选仓库或请求范围的 \`overview.md\` 页面中，建立有用的首轮解释。根据实际情况回答：

- 这个仓库是做什么的？
- 它由哪些主要部分构成，如何组织？
- 执行入口或数据入口在哪里？
- 从代码中可以看到哪些主要职责和边界？
- 重要路径在高层次上如何工作？
- 有哪些重要依赖、接口、配置点和限制？
- 还有哪些未知内容或需要深入调查的问题？

这些是引导性问题，不是强制标题。与任务无关或没有证据支撑的问题应跳过。AI 可以根据实际仓库和用户意图提出更合适的问题。

完整性应相对于已声明的 Source / Profile / 任务范围和验收标准判断。不要求枚举每个组件、目录、文件、函数或工程主题。

## 4. 任务级抽取

只有在多个属性、比较或关系追踪确实需要时，才派生任务级抽取约定。它可以定义：

- 问题和范围；
- 回答问题所需的字段；
- 每个字段需要的证据；
- 需要验证的关系；
- 排除项和验收标准。

该约定只在当前任务内生效，不会自动向全局 Schema 添加字段。

## 5. 关系

只有当关系与当前问题相关或需要复用时，才表示该关系。关系需要稳定的两端实体、精确的类型和方向、Evidence 引用，以及真实的状态。

示例包括代码层面的 \`calls\`、\`contains\`、\`depends_on\`、\`implements\`，数据层面的 \`reads\` / \`writes\`，运行时层面的 \`communicates_with\`，以及构建层面的 \`build_depends_on\`。语义不同的关系应使用不同类型。不得从构建图或目录布局推断运行时行为。

只有在相关时，才加入 repository、module、configuration 或 revision 等可选范围细节。

## 6. Page 元数据

每个实质性页面都必须有一个精简的通用 frontmatter 结构：

- \`id\`：稳定的 Page ID。
- \`title\`：便于人阅读的标题。
- \`type\`：页面类型。
- \`content_status\`：candidate / accepted / stale / superseded。
- \`change_id\`：所属候选 Change Set。
- \`source_manifest_version\`：Source Manifest Schema 版本。
- \`source_revisions\`：实际使用的 Source ID 和不可变 Revision ID。

条件字段：

- \`claim_ids\`：页面使用的 Claims。
- \`last_reviewed\`：有信息时填写最近审核时间。
- 仅当页面代表某个实体时，才填写可选实体 ID。

不适用的字段不要添加值为 null 的占位项。人类可读内容使用简体中文；Key、ID、符号和枚举使用规范英文。

根目录 AGENTS.md、wiki/index.md 和 wiki/log.md 属于管理文件，不是知识页面；它们依据 docs/wiki-maintenance.md 校验。

## 7. Claim 与 Evidence

每条重要事实陈述都必须表示为原子化 Claim，并关联来源 Evidence。

Claim 最少记录：

- \`claim_id\`、\`statement\`
- \`scope_type\` 和 \`scope_id\`（通常为 source 或 page；必要时可使用 Profile 定义的范围）
- \`status\`
- \`evidence_refs\`，并注明 supports / contradicts / qualifies

推断型 Claim 必须包含推理过程和相关假设。Unknown 必须指出缺失证据或尚未解决的问题。Stale 和 Contradicted Claims 不得作为当前事实展示。

Evidence 最少标识 \`evidence_id\`、\`source_id\`、\`revision_id\`、Adapter 定义的 Locator、\`evidence_type\` 和 \`status\`。不得向共享 Evidence 结构添加 \`repository_id\`、\`commit\` 或顶层 \`path\` 等来源专属别名。

Evidence 摘录是可选项，必须保持简短，并在必要时进行脱敏。外部分析器来源信息仅在需要时添加，且绝不能替代原始来源溯源信息。

## 8. Page-Source Map

每个实质性页面都有一条 Page-Source Map 记录：

- \`page_id\`、\`path\`、\`page_type\`、\`content_status\`
- 页面使用的 Claim ID
- 来源引用：Source ID、Revision ID、Evidence ID，以及必要的 Adapter 定义依赖 Locator

只记录实际检查过的依赖。不得编造仓库范围的依赖关系。映射缺失或不完整时，影响分析结果为 PARTIAL。

## 9. 增量更新

来源发生变化时：

1. 要求对应 Adapter 比较不可变版本，并返回发生变化的来源原生 Locator。
2. 通过 Evidence 和 Page-Source Map 将这些 Locator 映射到受影响的 Claims 和页面。
3. 将受影响的 Evidence 标记为 stale；Claims 在重新验证前也标记为 stale。
4. 重新检查变化的来源及必要的上下文。
5. 只更新受影响的页面，并保留无关的人工编辑。
6. 重新运行完整 Lint Skill，包括 AI Review 阶段。
7. 针对新的候选快照重新取得人工决策。

如果 Adapter 无法可靠地映射变更，应将影响范围标记为未知，并保守地扩大审核范围。
