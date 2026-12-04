# 总体架构

## 1. 设计目标

Engineer LLM Wiki 是一个以 Skill 为入口的工程知识构建与维护框架。它从多种工程来源中提取有证据支撑的知识，并持续维护这些知识。

架构将三类职责分开：

- **Wiki Core（知识核心）**：负责统一的知识生命周期、来源追溯、审核与发布治理。
- **Source Adapter（来源适配器）**：负责来源身份识别、版本解析、结构提取和来源原生定位。
- **Knowledge Profile（知识分析视角）**：负责领域解释、问题选择、可选概念以及面向具体任务的抽取指导。

核心原则：

> Source Adapter 回答“如何读取和定位来源”；Knowledge Profile 回答“应该理解和提取哪些工程知识”；Wiki Core 回答“如何保存、审核、更新和发布这些知识”。

这三者是相互独立的维度，不是一一对应的流水线。一个来源可以支持多个 Knowledge Profile；一个 Profile 也可以使用代码、文件、文档、媒体及其他已支持来源作为证据。

## 2. 架构总览

\`\`\`text
                         工程来源
          +----------------+-------------------+
          |                |                   |
       Git 仓库       文件 / 文档 / 媒体       其他来源
          |                |                   |
          v                v                   v
      Git Adapter      Filesystem Adapter   其他 Adapter
          |                |                   |
          +----------------+-------------------+
                           |
                       来源快照
                     + 原生定位信息
                           |
                           v
工程问题 / 任务 ---> Knowledge Profile
                           |
                      任务级问题
                       与抽取约定
                           |
                           v
                         Ingest
                           |
                           v
                        Wiki Core
      +--------------------+----------------------+
      |                    |                      |
    Pages              Claims / Evidence     Source Manifest
      |                    |                      |
      +--------------------+----------------------+
                           |
                    Page-Source Map
                           |
                        Change Set
                           |
                           v
                  Lint -> AI Review
                           |
                       人工批准
                           |
                       显式发布
                           |
                           v
                        已发布 Wiki

                  Query（只读）/ Update（增量）
\`\`\`

该图描述的是目标架构，并不表示每一种 Adapter 或 Profile 都已经实现。当前能力边界见第 10 节。

## 3. Wiki Core（知识核心）

Wiki Core 负责不受来源格式或知识领域影响、应当保持一致的能力。

| 核心职责 | 约定 |
|---|---|
| Knowledge Pages（知识页面） | 围绕有价值的问题和范围组织、供人阅读的解释 |
| Claims（观点） | 原子化、有明确范围、可审核的陈述 |
| Evidence（证据） | 支持、限定或反驳某条 Claim 的精确来源版本与来源原生定位 |
| Source Manifest（来源清单） | 登记逻辑来源，以及 Wiki 实际使用的不可变版本 |
| Page-Source Map（页面-来源映射） | 从 Wiki 页面 / Claim 反向索引到支撑它们的 Evidence |
| Change Set（变更集） | 记录候选知识变更、影响范围和快照绑定 |
| Query（查询） | 读取已接受的知识并返回有证据支撑的答案；默认只读 |
| Update（更新） | 重新验证受影响的知识，并生成候选变更 |
| Quality Gate（质量门禁） | 先执行确定性检查，再执行配置的 AI Review 阶段 |
| Governance（治理） | 人工批准与显式发布是两个独立决策 |

Core 不应依赖 Git 专属字段（例如分支名、commit 路径），也不应依赖特定格式的字段（例如解析器生成的 block ID、渲染页面坐标）。Core 保存或引用来源无关的身份信息；定位载荷则作为来源原生数据，由对应 Adapter 解释。

Core 不要求固定的实体分类体系。一次性发现保留在相关页面或任务级抽取记录中。只有当语义稳定、存在重复使用或真实的机器可读消费者，并且证据规则与迁移规则明确时，才扩展共享 Schema。

## 4. Source Adapter（来源适配器）

Source Adapter 封装某一类来源如何被识别、版本化、读取和定位。它的必需 / 可选逻辑操作、定位解析规则以及与 Skill 生命周期的映射，定义在[来源模型与适配器契约](source-model.md#9-source-adapter-operation-contract)中。这些是职责约定，不代表必须提供某种 API 或运行时。

Adapter 的职责：

1. 识别逻辑来源及其稳定身份。
2. 解析不可变的来源版本或快照。
3. 只读取已授权的来源范围。
4. 提取或暴露有界分析所需的结构单元。
5. 提供精确、可复现的来源原生定位。
6. 报告无法访问的内容、抽取警告、不支持的结构以及部分结果。
7. 使用工具时保留解析器 / 抽取器的来源信息。

Adapter 不负责判断某段文字是否是 Requirement、某个代码文件是否是 Component，或某张图是否表达运行时交互。这些解释属于 Knowledge Profile，并且必须有证据支撑。

### Adapter 类型

| Adapter | 来源身份 / 版本 | 定位示例 | 状态 |
|---|---|---|---|
| Git Repository | 仓库身份 + 完整 commit SHA | 仓库路径、行范围、符号、配置项 | 已实现 |
| 文件 / 目录（filesystem） | 稳定来源身份 + SHA-256 文件清单 | 相对路径、行范围、文件、可复核结构定位 | Skill 契约支持，见 [文件来源契约](filesystem-source.md) |
| 媒体 / 图示资源 | 资源身份 + 精确资源摘要及其父来源关系 | 资源区域、边界框、可见标签 / 元素 | 计划中 |
| 其他来源 | Adapter 定义的稳定身份和不可变版本 | Adapter 定义的原生定位 | 后续扩展 |

该表区分当前 Skill 契约与未来扩展，不是文件格式清单。当前阶段不定义文件格式白名单、首选解析器或固定来源分类。只有真实工作流需要时才增加 Adapter。

### 解析器与抽取器的边界

解析器是 Adapter 内部的实现细节，不是 Wiki Core 的依赖。Adapter 可以按需使用解析器、直接检查文件包、命令行工具或多模态模型。其输出必须保留原始来源身份和定位信息。

- 解析器必须可替换。
- 解析器输出是派生抽取数据，不是权威来源。
- 当解析器版本、配置、抽取快照和警告会影响可复现性时，必须记录这些信息。
- 不支持或仅部分抽取的内容必须明确标记为限制。
- 不要求每次安装都具备解析器、AST 引擎、编译器、外部分析器或二进制依赖。

## 5. Knowledge Profile（知识分析视角）

Knowledge Profile 定义如何理解一类工程问题。它可以规定：

- 首轮分析时常见的问题和有用的解释视角。
- 可选的领域概念及关系语义。
- 证据解释规则和常见歧义。
- 面向具体任务的抽取指导与验收标准。
- 在确实有助于导航时采用的可选页面组织约定。

Profile 不是强制检查清单。它不得要求每次运行都生成所有列出的实体、字段或页面。实际创建什么，应由用户问题和来源证据决定。

### Profile 指导与执行状态

每个 Profile 都在 \`profiles/\` 下有自己的可复用指令文档。Profile 的选择、组合、激活和生命周期规则统一定义在[知识分析视角契约](knowledge-profiles.md)中。

| Profile ID | 指导文档 | 主要关注点 | 当前状态 |
|---|---|---|---|
| \`code\` | [代码知识分析视角](../profiles/code.md) | 软件做什么，以及关键路径如何实现 | 可通过共享 Ingest / Query / Update / Lint 与 Git / filesystem Adapter 执行 |
| \`spec-design\` | [规范 / 设计知识分析视角](../profiles/spec-design.md) | 系统被要求或预期做什么，以及适用的约束 | 当 来源单元可被宿主读取和定位时，可通过共享 Ingest / Query / Update / Lint 执行 |
| \`architecture-synthesis\` | [架构综合分析视角](../profiles/architecture-synthesis.md) | 不同来源和视角的证据如何关联 | 可在受支持来源及选定领域 Profile 上，通过共享 Ingest / Query / Update / Lint 执行 |

Profile 文档是推理指导，不是解析器、Schema 或来源 Adapter。共享 Ingest / Query / Update / Lint Skills 根据知识目标或受影响知识范围加载选定的 Profile。来源类型不会决定 Profile；选择了 Profile 也不会自动补齐缺失的 Adapter 能力。

所有 Profile 共用同一套 Core Claim / Evidence 模型和生命周期。它们不会创建独立的 Wiki 引擎、Manifest、审核系统或发布流程。

## 6. 统一 Ingest 与跨来源综合

Ingest 是唯一负责实质性知识生产的阶段：

1. 通过适用的 Adapter 解析请求的来源范围和不可变版本。
2. 理解用户问题，并选择最小且足够的 Profile 集合。
3. 只有在确实需要多个属性、比较或关系时，才派生任务级抽取约定。
4. 检查相关来源单元和证据；先理解整体目的与主线。
5. 创建原子化 Claims、精确 Evidence 和有用的 Wiki 页面。
6. 涉及多个来源或 Profile 时，综合有证据支撑的视角，并记录冲突或缺口。
7. 更新实际检查过的来源对应的 Source Manifest 和 Page-Source Map。
8. 生成候选 Change Set，交由统一质量门禁处理。

不存在单独的强制 Integrate 阶段。跨来源综合属于 Ingest，因为它是对已解析来源进行的推理任务，不是独立的来源生命周期。

### 设计意图与实际实现

设计文档和源代码可能描述不同类型的事实：

- Requirement 或 Design Claim 记录规范要求或设计意图。
- Implementation Claim 记录实际检查到的代码行为。
- Test Claim 记录特定测试或测试结果能够证明的内容。

不要把它们合并为一条 Claim，也不要假设其中一种天然覆盖另一种。发生不一致时，保留两种来源视角，记录矛盾及适用范围；当冲突会影响决策时，交由人工解决。

## 7. Evidence 与来源追溯

每条重要事实都必须能够追溯到不可变的来源版本，以及对应 Adapter 能够重新打开的精确定位。

通用 Evidence 结构与来源类型无关，包含：

- Evidence ID。
- Source ID 和不可变 Revision 引用。
- 定位类型及来源原生定位载荷。
- 证据类型和状态。
- 与 Claim 的关系：支持、限定或反驳。
- 可选的抽取来源信息和简短、安全的摘录。

定位载荷由对应 Adapter 解释。示例包括 Git 行范围、结构路径、block 或表格坐标、渲染区域或媒体资源区域。

仅有文件名、标题、页码、分支名、脱离抽取快照的解析器 block ID，或未固定版本的 URL，都不足以构成来源追溯。必须使用精确来源版本；如果无法证明定位连续性，应保留不确定状态。

Wiki 工作区使用来源无关的 Source ID、Revision ID 和 Adapter 定义的 Locator，序列化 Source Manifest v1、Evidence v1 和 Page-Source Map v1。Git Adapter 提供完整 commit SHA 和 Git 原生定位载荷；filesystem Adapter 提供 SHA-256 清单 Revision 和文件 Locator。这是唯一受支持的存储代际；旧版本或不匹配的版本会被拒绝，不执行自动迁移。

## 8. 统一工作流与状态边界

\`\`\`text
Init -> Ingest -> Lint（确定性检查 -> AI Review）
     -> 人工批准 -> 显式发布

Query  ：默认只读
Update ：重新验证已变化的来源和受影响知识，然后进入相同门禁
\`\`\`

- Init 是轻量初始化，不负责深度知识抽取。
- Ingest 负责生成实质性的候选知识。
- Lint 是唯一的质量检查入口。必须先通过确定性检查，才能进入配置的 AI Review 阶段。
- AI Review PASS 不等于人工批准。
- 人工批准绑定到精确候选版本及相关来源版本。
- 发布必须获得单独的明确授权。
- Update 保留已接受历史和人工编辑；来源变化会使受影响的 Evidence / Claims 失效，直到重新验证。

当前执行语义仍由状态机、Skill 契约、快照绑定、失败处理和发布恢复文档共同约束。

## 9. 约束与非目标

该架构不要求：

- RAG、Embedding、向量数据库、文档聊天应用或托管检索服务。
- 自建服务端、CLI 运行时、编排服务或 MCP Server。
- AST、Tree-sitter、Clang AST、编译器执行或预计算代码索引。
- 预定义文件格式白名单，或固定的解析 / 抽取工具。
- 大型 Universal Schema 或穷举式实体清单。
- 独立 Integrate Skill 或强制多来源工作流。
- 自动解决冲突、自动人工批准或自动发布。

## 10. 当前实现边界

本架构定义了一套规范的来源无关存储契约。共享 Ingest / Query / Update / Lint 路由可在宿主能够读取且能够精确定位的 Git 或 filesystem 来源上执行已定义的 Profile。

| 能力 | 当前状态 |
|---|---|
| Wiki Core 生命周期与质量治理 | 适用于 Git 和 filesystem 来源工作流 |
| 来源无关的 Source Manifest v1 / Evidence v1 / Page-Source Map v1 | 已实现，是唯一受支持的存储代际 |
| Git Source Adapter | 已实现 |
| Code Knowledge Profile | 已通过共享 Ingest / Query / Update / Lint 实现；支持 Git 和 filesystem 来源 |
| Spec / Design Profile | 当 来源单元可被宿主读取和定位时，可通过共享 Ingest / Query / Update / Lint 执行 |
| Architecture Synthesis Profile | 可在受支持来源和选定领域 Profile 上，通过共享 Ingest / Query / Update / Lint 执行 |
| 普通文件与目录 Adapter | Skill 契约支持；无需 Git |
| 涉及普通文件 / 目录的跨来源 Ingest | 共享 Skill 支持；待宿主实际验证 |

实施验证顺序：

1. **验证当前 Git 工作流**——使用一个真实仓库，记录可复现的 Init、Ingest、仅基于 Wiki 的 Query、辅助来源核验的 Query、Lint / AI Review、人工批准和显式发布结果。另用普通文件 / 目录和混合来源验证同一流程及字节摘要核验。
2. **验证增量维护**——使用后续来源版本，验证变更路径影响映射、Evidence / Claim / Page 的过期与重新验证、人工编辑保留、批准失效和安全发布恢复。
3. **在真实用例需要时增加外部文档支持**——实现格式无关的 Document Source Adapter，并决定扩展 Spec / Design Profile，还是增加更广义的 Engineering Document Profile。在获得代表性来源之前，不预先确定文件格式白名单或解析器。
4. **验证代码与设计联合理解**——对 Git 中跟踪的代码和设计资料，使用共享 Ingest 组合 \`code\`、\`spec-design\` 和 \`architecture-synthesis\`，并始终区分设计意图与实际观察到的实现。使用同一流程验证独立文档来源及混合 Git / filesystem 来源。

以上是能力验证顺序。普通文件 / 目录不要求 Git；格式支持和端到端效果仍需在目标宿主验证。


## 11. 目标知识组织与多源对齐

当前 Page / Claim / Evidence 契约提供来源追溯基础，但尚未正式定义两套关联的知识成果：工程认知 Wiki（Code-light）与代码实现 Wiki（Code-deep），也尚未完整定义 Module + Topic 双视角、多源知识对齐及两套知识的更新关系。

这些属于下一阶段目标设计，不应误认为当前已实现能力。两套知识成果的边界、来源角色、对齐流程、上下文使用方式和 _meta 简化建议统一记录在[工程知识组织、多源对齐与元数据简化方案](knowledge-organization-reconciliation-and-meta-simplification.md)。

在真实模块完成端到端验证前，不修改现有 Schema、不自动迁移现有 Wiki，也不新增独立 reconcile Skill。
