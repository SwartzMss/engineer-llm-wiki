# Knowledge Profile 契约

## 1. 目的

Knowledge Profile（知识分析视角）定义 Wiki 应如何理解一类工程问题。它提供领域推理视角，而不是来源解析器、工作流引擎或独立的 Wiki 实现。

Profile 是存放在 \`profiles/\` 下的可复用指令文档。Skill 只加载当前任务需要的 Profile 指导。Profile 本身不是可独立调用的 Skill，也不要求 API、插件、服务或运行时。

每个 Profile 文档中的稳定 \`profile_id\` 用于路由和运行报告。它不是 Source ID、Claim 字段、Evidence 字段，也不是新增的全局 Wiki Schema 记录。

## 2. Profile 职责边界

Knowledge Profile 可以定义：

- 该领域有用的问题和解释视角。
- 可选概念及关系语义。
- 证据解释规则和常见歧义。
- 面向具体任务的抽取指导和验收标准。
- 在确实有助于导航时采用的可选页面组织约定。

Profile 不得：

- 负责来源身份、版本解析、访问控制、解析或定位解析。
- 要求每次运行都生成所有列出的概念、页面或字段。
- 为一次性问题引入庞大的全局 Schema。
- 重复定义共享的 Claim / Evidence / Source Manifest / Page-Source Map 模型。
- 把来源标题、文件名、目录或图示标签当作领域含义的证据。
- 覆盖 Source Adapter 对访问、版本和定位所作的保证。
- 仅因为存在 Profile 指导文件，就宣称相关能力已经可执行。

应该使用哪个 Profile，由用户期望的答案和实际检查到的证据决定。不能仅凭来源类型或文件扩展名选择 Profile。

## 3. Profile 选择

根据知识目标选择 Profile，而不是根据来源的存储方式或文件格式选择。

1. 理解用户的问题，以及什么样的答案才能满足需求。
2. 确定相关 Source，并验证所需 Adapter 能否解析和检查这些来源。
3. 选择推理规则足以覆盖请求答案的最小 Profile 集合。
4. 检查所选 Profile 的执行状态，以及当前环境可用的 Skills / Adapters。
5. 只加载选中的 Profile 文档。其他 Profile 的概念保持未激活状态。
6. 如果用户要求的 Profile 虽有文档，但没有可执行工作流，应明确报告限制。不得静默替换为其他 Profile，也不得声称覆盖能力等价。
7. 如果任务在不同知识目标之间存在实质性歧义，提出一个聚焦的澄清问题；否则选择最窄且合理的 Profile，并说明选择结果。

示例：

- “这个仓库是做什么的，主流程如何运行？”选择 \`code\`。
- “这个设计要求系统做什么，有哪些约束？”选择 \`spec-design\`，不受来源文件格式或表现形式影响。
- “实际实现是否符合设计要求？”在所需 Source 和执行路径可用的前提下，选择相关领域 Profile，并组合 \`architecture-synthesis\`。

## 4. Profile 组合

任务可以使用一个 Profile；当问题确实需要时，也可以组合多个 Profile。它们之间是多对多关系：

- 一个 Profile 可以解释多种 Source 类型的证据。
- 一个 Source 可以通过多个 Profile 进行分析。
- Source Adapter 不意味着某个 Profile 存在；Profile 也不意味着相应 Adapter 存在。

组合 Profile 时：

- 在明确不同视角之间的关系之前，保持各自的 Claims 独立。
- 为每条 Claim 保留其 Source ID、不可变 Revision ID 和 Adapter 定义的 Locator。
- 只通过与任务相关且有证据支撑的关系连接 Claims。
- 记录矛盾、适用范围差异和证据缺失，不要将它们压平成一句结论。
- 只有跨来源或跨视角推理确实重要时，才使用 Architecture Synthesis；它不是强制阶段。

## 5. 激活规则与工作流边界

- **Init**：与 Profile 无关。它建立来源身份、版本、访问状态和导航提示；不选择领域 Profile，也不创建领域 Claims。
- **Ingest**：为当前任务选择并应用最小且受支持的 Profile 集合。将选中的 \`profile_id\` 记录到 Analysis Plan，并在各任务中应用相应 Profile。
- **Query**：遵循被查询的已接受知识所对应的 Profile 范围。只有通过可用 Adapter，且遵循所选 Profile 的解释规则，才可以检查来源。
- **Update**：保留受影响知识原有的 Profile 范围。不得在未说明的情况下将已有 Claims 重新归类到另一个 Profile。
- **Lint / AI Review**：根据声明的 Source / Profile / 问题范围评估完整性和正确性。不得要求未激活 Profile 的可选概念。

可以在现有运行计划和报告中将 Profile ID 作为范围说明记录。不得仅为记录 Profile 选择结果，就给 Source Manifest、Evidence、Page-Source Map 或共享 Claim 结构新增 Profile 字段。

## 6. 可用 Profile

| Profile ID | 指导文档 | 用途 | 当前执行状态 |
|---|---|---|---|
| \`code\` | [Code Knowledge Profile](../profiles/code.md) | 理解软件目的、边界、主流程和实现 | 可通过 \`wiki-ingest\`、\`wiki-query\`、\`wiki-update\`、\`wiki-lint\` 与 Git / filesystem Adapter 执行 |
| \`spec-design\` | [Spec / Design Knowledge Profile](../profiles/spec-design.md) | 理解需求、设计意图、设计理由、约束和验证意图 | 当对应 Adapter 和宿主能够读取并定位所选来源单元时，可通过共享 Ingest / Query / Update / Lint 执行 |
| \`architecture-synthesis\` | [Architecture Synthesis Profile](../profiles/architecture-synthesis.md) | 比较并综合不同来源和领域视角的证据 | 可在受支持来源及选定领域 Profile 上，通过共享 Ingest / Query / Update / Lint 执行 |

## 7. 共享知识模型

所有 Profile 使用同一个 Wiki Core：

- **Page**：解释一个有价值的问题或知识范围。
- **Claim**：记录一条原子化且有明确范围的陈述。
- **Evidence**：记录精确的来源版本和定位。
- **Source Manifest**：记录来源身份和版本历史。
- **Page-Source Map**：记录页面 / Claim 对 Evidence 的依赖。
- **Change Set**：记录候选知识变更及其审核边界。

Profile 可以建议可选概念或关系，但不能创建独立的存储引擎或证据系统。如果某个概念只需要使用一次，就将它保留在页面正文或任务级抽取约定中。

## 8. 问题驱动的 Profile 演进

只有满足以下条件时，任务级字段或概念才可以提议进入共享 Schema：

1. 含义和值类型稳定。
2. 在独立问题或来源中反复出现，或者确有下游消费者需要。
3. 能够清晰定义其抽取规则和证据规则。
4. 在适用时，明确 Unknown、Not Applicable、Stale 和 Conflict 等状态。
5. 相比普通 Claim、页面章节或已有关系，确实能提供额外价值。
6. 已理解版本管理、兼容性、迁移和 Lint 影响。

不得在 Ingest 或 Query 过程中静默修改全局 Schema。应记录提议并单独审核。优先选择能够保留证据并回答真实问题的最小模型。

## 9. 跨 Profile 一致性

当两个 Profile 从不同视角描述同一个系统时：

- 将设计意图和实际观察到的实现记录为不同 Claims。
- 为每条 Claim 保留来源版本和定位。
- 不得仅根据需求推断实现，也不得仅根据实现推断设计意图。
- 明确记录矛盾和适用范围边界。
- 测试只能作为其测试配置和断言实际能够证明内容的证据。
- 当冲突会改变工程决策时，要求人工解决。

跨 Profile 综合发生在确实需要它的有界 Ingest 任务中，不需要单独的 Integrate Skill 或另一套 Wiki。
