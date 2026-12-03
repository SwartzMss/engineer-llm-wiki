# 来源证据与溯源

> 普通文件 / 目录来源同样支持证据定位，规范见 [Filesystem Source](filesystem-source.md)。以下 Git 专属规则只适用于 Git Adapter。

> **范围：** 本文定义 Git-backed Source 的证据和 Locator 约定。当任何 Knowledge Profile 使用 Git Adapter 时，都适用这些约定；Profile 专属解释仍由选定 Profile 的指导负责。来源无关的记录契约定义在 [Source Model](source-model.md) 和 [Claim / Evidence Model](claim-evidence-model.md) 中。新的 v4 Evidence 将 Git 路径存放在 Adapter 定义的 Locator 载荷中；本文不定义全局 Locator Schema。

## 1. 目的

Wiki 是派生知识层。源代码、构建 / 配置文件、部署定义、测试和维护中的工程文档仍然是权威来源。每条重要 Claim 都必须能够追溯到推导它所依据的精确来源 Revision。

规范的 Claim、Evidence 和 Page-Source Map 数据模型定义在 docs/claim-evidence-model.md。可复用记录格式见 references/claim-template.md 和 references/page-source-map-template.md。

## 2. 必需溯源信息

对于 Git Adapter，每个仓库 Source 都应记录：

- 稳定的 Source ID；
- 所选工作区中的来源路径；只有当 Git submodule 对检查范围有贡献时，才记录其路径和 pin；
- 可用时记录规范仓库身份；
- 作为不可变 Revision ID 的固定完整 commit SHA；
- 仅作为信息元数据的 branch / tag；
- 已读取的 AGENTS.md 路径；
- 使用的仓库身份和精确来源 Revision；
- Ingest 时间戳。

只有当仓库和任务确实需要时，才记录构建、运行时或部署变体观察。不得假设一个已检查变体代表所有变体。

绝不得在 Manifest 或 Wiki 中存储凭据、访问 Token、私钥或秘密值。

## 3. Evidence Locator

Git Adapter 的 Locator 示例：

1. 固定 commit 下的仓库相对路径和行范围。
2. 稳定的 symbol / function / type，以及文件路径和 commit。
3. 配置 Key 或 XML / JSON / YAML 路径，以及文件路径和 commit。
4. 文档标题 / 章节，以及文件路径和 commit。
5. 生成产物路径，以及生成上下文和来源 commit。

Git 路径如果没有完整 commit Revision ID，就不足以支撑已审核 Claim。只有行号而没有路径也不够。Branch 名称不是来源 Revision。

## 4. Evidence 类型与状态

Evidence 类型：

- implementation：可执行源代码；
- declaration：接口 / 头文件 / 类型声明；
- configuration：启动、权限、服务、构建或部署配置；
- static_analysis：明确使用的静态分析工具输出，作为派生证据处理；
- documentation：维护中的技术文档或 README；
- test：能够证明行为的测试代码或测试结果；
- history：commit 或变更记录。

Evidence 状态与 Claim 状态相互独立：

- valid；
- unverified；
- stale；
- inaccessible；
- conflicting；
- redacted。

行为类 Claim 优先使用实现 / 配置证据。注释和 README 描述可以作为上下文，但不能覆盖与之矛盾的实现证据。

## 5. Claim-to-Evidence 映射

每条重要 Claim 都必须映射到一条或多条具体 Evidence 记录。每条关联都要说明 Evidence 是支持、反驳还是限定该 Claim。不要只在页面附上一大串通用来源列表，却不说明哪个来源支撑哪条 Claim。

对每条 Claim，检查：

- 被引用来源是否支撑这条精确陈述？
- 来源是否属于正确的 Source ID 和不可变 Revision ID？
- 证据是否适用于所声明的 Source Revision 和明确限定的变体？
- 证据证明的是实际行为，还是仅仅证明声明 / 构建依赖？
- 是否遗漏相关条件、编译标志、功能保护宏、错误路径和配置分支？
- 陈述是否原子化且范围明确？

推断型 Claim 必须包含推理过程和假设。Unknown Claim 必须指出缺失证据。否定性 Claim 必须定义检查范围和方法。

## 6. 敏感信息

不得将凭据、Token、私钥、个人数据或敏感载荷复制到 Wiki 页面、报告、示例或审核产物中。

遇到敏感材料时：

- 停止复制摘录；
- 只保留安全的来源 Locator 和 Evidence 元数据；
- 将 Evidence 状态设置为 redacted，并记录非敏感原因；
- 报告受影响路径和所需处理方式，不回显秘密值；
- 遵循来源项目的事件 / 秘密信息处理流程。

## 7. 工具派生产物

如果明确使用外部静态分析或其他分析工具，应在可用时记录其精确版本、来源 commit、分析范围和产物 Locator。将工具输出视为派生候选证据，并对照原始来源验证重要发现。不得将生成的依赖数据视为运行时行为或 IPC 的证明。

## 8. 来源 Revision 变化

Git Source Revision 发生变化时：

- 比较新旧完整 commit SHA；
- 识别变化路径；
- 将来源于变化路径的 Evidence 标记为 stale，直到重新验证；
- 将依赖它们的 Claims 和页面标记为 stale；
- 使用 Page-Source Map 找出所有依赖页面；
- 在可能时重新验证受影响接口 / 关系的两端；
- 保留此前已审核的 Wiki 历史。

不得静默更新记录的来源 commit，却仍将旧 Evidence Locator 标记为 verified。如果无法可靠映射影响范围，应将其标记为 unknown，并保守地扩大审核范围。

## 9. Evidence 质量

高质量 Evidence 记录必须具体、可复现、限定到精确来源 Revision 和相关配置，并且足以支撑精确 Claim。如果证据是间接的，应将 Claim 标记为 inferred 并解释推理过程。如果无法检查来源，应标记为 unknown 或 inaccessible；绝不能伪造 Locator。
