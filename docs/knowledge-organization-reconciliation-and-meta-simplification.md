# 工程知识组织、多源对齐与元数据简化方案

> 状态：架构提案（Proposal）。本文记录目标设计，不代表已经实现，也不授权自动迁移现有 Wiki。

## 1. 决策摘要

Engineer LLM Wiki 应维护一套统一的 Canonical Engineering Wiki，同时支持两类消费者：

- 知识查询：Web Chat 使用轻量、问题相关的上下文理解系统、模块和主题。
- 工程任务：需求分析、架构设计和详细设计工作流使用深度上下文获取模块、主题、流程、接口、状态、约束和证据。

Wiki 是长期知识资产，不是详细设计文档集合，也不是源码副本。知识应尽可能完整地解释重要工程行为，但不追求逐文件、逐函数或逐字段穷举。

目标设计采用以下原则：

- Module + Topic 双视角：Module 解释系统结构和职责边界；Topic 解释跨模块的功能领域或工程问题。
- Workflow、Concept、Decision、Synthesis 等页面按复用价值创建，不建立强制实体清单。
- 当前代码、设计文档和历史 Wiki 分别形成有证据的知识视角，再进行重复、互补、冲突和时效性分析。
- Chat 和 Engineering Design 使用不同读取深度，不维护两套 Wiki。
- 保留真正支撑来源追溯和增量维护的元数据；把可由 Git、页面内容或索引推导的重复记录改为派生数据；把一次性执行记录移出长期知识目录。

## 2. 产品边界：知识、上下文与交付物

| 层次 | 职责 | 示例 |
|---|---|---|
| Canonical Engineering Wiki | 长期保存系统知识、模块知识、主题知识、证据和历史差异 | 系统架构、模块职责、休眠流程、接口关系 |
| Context Builder | 根据任务目标选择和组织必要知识 | Chat Context、需求分析 Context、详细设计 Context |
| Engineering Deliverables | 针对某个需求或变更生成的任务型成果 | 需求分析、架构设计、详细设计、接口设计、测试设计 |

详细设计文档不是 Wiki 页面。它可以引用 Wiki 页面和 Evidence，但应保留自己的需求范围、设计决策、待确认事项和版本，不应把一次需求的临时方案写成长期事实。

Wiki 也不能成为详细设计生成的唯一事实来源。它提供已沉淀的知识基线；涉及本次变更的关键行为、接口和配置仍须按当前固定源码版本重新核验。

## 3. 知识组织：Module + Topic 双视角

### 3.1 Module：结构视角

Module 用来回答系统由哪些重要模块组成、每个模块解决什么问题、负责什么和不负责什么、入口与边界在哪里、上下游依赖是什么，以及模块内部有哪些关键流程、接口、状态和数据。

Module 页面围绕稳定职责边界组织，不机械地为每个目录、文件、类或函数建页。

### 3.2 Topic：功能与问题视角

Topic 用来解释一个功能领域如何跨模块完成、一个工程问题涉及哪些模块和流程、多个模块如何共同维护某种状态或完成某项能力。

例如 Power Management Topic 可以关联 Power Manager、Service Manager、Communication Manager，并解释休眠、唤醒、状态同步和异常恢复。

Topic 不是 Module 的父目录，也不是 Knowledge Profile。一个 Module 可以参与多个 Topic；一个 Topic 可以关联多个 Module。Topic 提供跨模块综合解释，并链接到模块页面，不复制整篇模块说明。

### 3.3 其他可选页面类型

| 类型 | 用途 | 创建条件 |
|---|---|---|
| Overview | 系统或知识范围的入口 | 每个明确系统范围需要可读入口 |
| Workflow | 描述有顺序、状态或生命周期的行为 | 流程有复用价值且有足够证据 |
| Concept | 解释可复用的机制、协议、算法或原理 | 跨模块复用，单独解释能改善理解 |
| Decision | 记录真实架构 / 设计决策及理由 | 存在可验证的决策记录或来源 |
| Synthesis | 保存跨来源、跨模块的稳定综合结论 | 有持续复用价值，不只是一次性回答 |
| Comparison | 对比平台、版本、设计方案或实现差异 | 对象、范围和依据明确 |

这些是可选的页面组织方式，不是全局 Schema 的强制实体列表。一个 Topic 页面可以包含 Workflow 或 Synthesis 内容；只有独立页面明显改善导航、复用或更新时才拆分。

### 3.4 Topic、Profile 和页面类型不可混淆

- Knowledge Profile 决定从什么推理视角理解来源，例如 Code、Spec / Design、Architecture Synthesis。
- Topic 是被理解和沉淀的工程主题，例如电源管理、启动、OTA、诊断。
- Page Type 表示知识页面的组织用途，例如 Module、Topic、Workflow。
- Source Role 表示来源在某项判断中的作用，例如当前实现、设计意图、历史知识。

这四个维度相互独立。

## 4. 知识深度：完整而非冗长

| 层级 | 目标 | 典型内容 |
|---|---|---|
| L0 系统级 | 建立整体认知 | 系统目的、边界、架构、核心模块、主流程 |
| L1 模块 / 主题级 | 解释职责和协作 | 模块职责、Topic 关联、入口、接口、依赖 |
| L2 行为机制级 | 解释关键行为 | 核心流程、状态转换、数据流、生命周期、异常、并发、平台差异 |
| L3 实现细节级 | 支撑精确工程任务 | 关键函数、数据结构、算法、配置项、源码 Locator |

建议所有重要 Module 和 Topic 至少达到 L0/L1 所需理解程度；系统主线、核心功能和高风险模块深入到 L2；L3 由具体问题和需求影响范围触发，不穷举所有实现细节。

覆盖率与深度分别评价。页面数量、Claim 数量和文件覆盖率都不能单独代表知识质量。

## 5. 多源知识对齐

### 5.1 来源角色

| 来源角色 | 常见来源 | 能够支持的判断 |
|---|---|---|
| Current Implementation | 选定的最新代码 commit、配置、接口定义 | 该固定源码版本实际包含什么实现 |
| Design Intent | 设计文档、需求、接口规范、架构决策 | 系统被要求或预期如何工作，以及记录的设计理由 |
| Historical Knowledge | 旧在线 Wiki、历史说明、问题记录 | 过去的理解、经验、问题背景和历史结论 |
| Runtime / Deployment Evidence | 实际部署版本、运行配置、测试结果、运行记录 | 特定环境实际部署或观察到什么 |

“最新代码”必须指明具体 commit 或不可变快照，不能只写分支名或“当前”。最新源码不自动等于已部署版本。

### 5.2 不设置全局来源优先级

- 当前源码行为：优先检查固定版本代码及相关配置；测试只能证明其实际覆盖和执行的范围。
- 设计目标与理由：优先检查正式设计、需求和决策记录。
- 历史原因：优先检查带版本和时间范围的历史记录。
- 当前线上行为：需要部署与运行证据，不能仅由最新源码推断。
- 设计是否落实：分别建立设计 Claim 和实现 Claim，再比较两者。

代码与设计不一致时，不得自动把设计判为过期，也不得自动把实现偏离判为 Bug。缺少决策或验证证据时，保留差异并标记未知。

### 5.3 对齐结论

| 结论 | 含义 |
|---|---|
| Aligned | 不同来源在相同范围和语义上相互一致 |
| Complementary | 来源描述不同方面，可以互补 |
| Implementation Ahead | 当前实现包含设计资料未描述的行为 |
| Design Ahead | 设计描述了目标行为，但当前检查的实现尚未体现 |
| Divergent | 来源对同一行为给出实质不同的描述，原因未解决 |
| Historical | 内容仅适用于明确的历史版本或时期 |
| Unknown | 证据不足，无法判断 |

Duplicate 是内容关系，不是知识有效性状态。发现重复时，合并到最合适的 Canonical 页面并保留来源引用，不丢弃不同来源的独立证据。

### 5.4 对齐流程

1. 固定每个来源的不可变版本和声明范围。
2. 分别抽取 Code、Spec / Design 和 Historical Wiki 的知识视角。
3. 识别共同的 Module、Topic、Workflow、Interface 等知识对象；名称相同不自动代表实体相同。
4. 对相同主题的 Claims 做语义比较，识别重复、互补、冲突、适用范围差异和历史有效期。
5. 对关键差异重新打开双方原始 Evidence；不能只比较摘要或页面文字。
6. 形成当前实现、设计意图、历史背景和未解决差异各自清晰的结论。
7. 更新 Module / Topic 页面和必要的跨模块综合；保留来源引用和未知项。
8. 独立复核遗漏、错误合并、冲突误判和证据不匹配。

Alignment Matrix 是一次 Ingest / Update 的分析产物，不应成为每条知识都必须维护的永久全局 Schema。仅在复杂、多源或需要人工处理差异的任务中持久保存完整矩阵；普通任务可将结论直接写入知识页面和简短报告。

## 6. 一个 Wiki、两种上下文组装策略

### 6.1 Chat Context Builder

Web Chat 默认读取 Wiki Index / Overview、与问题相关的 Topic 和 Module 页面、相关 Workflow / Concept / 关键关系，以及回答需要的 Evidence 和来源版本。

当知识过期、冲突或证据不足时，再定向核验原始来源。不要为普通问题加载整个 Wiki，也不要把一次 Query 自动写回知识库。

### 6.2 Engineering Context Builder

需求分析、架构设计和详细设计需要更深的上下文：

1. 解析需求目标、范围和验收标准。
2. 从 Topic / Module 关系定位可能受影响的知识范围。
3. 读取相关模块的职责、接口、状态、流程、数据流、生命周期和异常机制。
4. 读取相关设计意图、历史决策、平台差异和未解决问题。
5. 对关键实现结论重新核验当前固定版本源码、配置和适用测试。
6. 区分现有能力、新需求、差距、设计选择和待确认事项。
7. 生成任务型工程交付物，并引用 Wiki 与原始 Evidence。

上下文应按需求影响范围扩展，而不是把整个 Wiki 塞进模型上下文。

## 7. Ingest、Query 和 Update 的职责

- Ingest：独立理解来源，构建 Module / Topic 知识，完成首次多源对齐并生成候选知识。
- Query：使用同一 Wiki 回答问题；有价值的新综合只有在用户明确授权后才进入 Query Capture。
- Update：任一来源发生变化时，根据来源依赖识别受影响的 Module、Topic、Workflow 和 Claim，重新检查相关来源视角并执行对齐。
- Lint / Review：检查证据、范围、知识覆盖、跨页面一致性、对齐结论和重要遗漏。

Update 的触发可以来自代码、设计文档或历史 Wiki 中的任一来源。影响分析必须跨来源进行，但不能把无关来源变化自动扩大成全库重建。

## 8. 当前 _meta 设计审查与简化建议

当前 Git 仓库本身没有名为 meta 的运行目录。当前规范定义的是生成目标 Wiki 中的 wiki/_meta；references/ 下的 YAML / Markdown 是这些运行记录的模板，不是每次 Wiki 都必须生成的文件。

当前规范中的主要记录包括：

- source-manifest.yaml
- claims/<claim-id>.yaml
- evidence/<evidence-id>.yaml
- page-source-map.yaml
- changes/<change-id>/ 下的 Change Set、Analysis Plan 和各类报告
- 外部 Registry 中的 Snapshot Binding、Change Progress、Publication Progress 及阶段产物

这些记录并非全部没有价值，但目前把知识事实、增量索引、一次性执行状态、审批审计和发布恢复放进了同一套复杂生命周期。对于以 Coding Agent Skills 和 Git Wiki 为主要运行方式的项目，默认流程负担偏重。

### 8.1 逐项判断

| 当前记录 | 判断 | 建议 |
|---|---|---|
| Source Manifest | 必需 | 保留。它是 Source ID、Adapter、不可变 Revision 和来源角色的规范登记；可精简字段，不重复保存可推导信息 |
| 独立 Claim 文件 | 当前默认过细 | 不再要求每个原子事实都创建一个 YAML 文件。重要 Claim 就近写在所属 Markdown 页面，附稳定 ID（确有跨页复用时）和 Evidence 引用 |
| 独立 Evidence 文件 | 当前默认过细 | 将精确来源版本、Locator、证据类型和 Claim 关系就近写在页面的 Evidence 引用块 / 表格中。高复用或复杂证据再独立记录 |
| Page-Source Map | 有用，但不应是重复事实源 | 由页面内 Claim / Evidence 引用和页面链接生成可重建的影响索引。仅无法从页面引用推导的已检查依赖才作为补充记录 |
| 每次 Ingest 的 Analysis Plan | 不应一律强制 | 多来源、多 Topic、长任务、部分完成或需要续作时保留；简单单模块 Ingest 使用简短任务摘要即可 |
| Change Set | 需要变更边界，但当前字段偏多 | 优先用 Git branch / candidate commit / PR 表达候选范围。没有外部 PR 工作流时才保留精简 Change Record |
| Lint Report | 需要结果，不需要全部永久驻留知识目录 | 详细报告作为候选审核附件或外部运行产物；Wiki 只保留最终审核结论及必要链接 |
| Human Decision | 必须保留人工决策事实 | 优先使用现有 PR Review / 合并记录；没有可用 PR 机制时使用精简决策记录，绑定候选 commit |
| Snapshot Binding / 外部 Registry | 当前默认设计过重 | Git-backed Wiki 默认先提交隔离候选分支，再用候选 commit SHA 绑定审核。Commit Tree 已绑定 Wiki 文件和其中的 Source Manifest；不默认要求额外 patch 包、外部 Registry 和重复摘要 |
| Publication Plan / Progress | 普通 Git 发布不需要 | 普通发布以经过批准的候选分支合并为准，Git 历史用于恢复和审计。只有存在 Git 以外、多步骤、不可重复副作用时才引入发布计划和进度 |
| wiki/index.md | 保留 | 作为面向人和 Chat 的导航入口；由页面生成或校验，不作为工程事实的权威来源 |
| wiki/log.md | 可选、精简 | Git 历史是变更审计主记录。若保留 Log，只记录重要知识更新摘要，不默认记录普通 Query 和每个内部阶段 |
| AGENTS.md | 保留但保持短小 | 只放 Wiki 本地维护约定和 Skill 入口，不复制整套状态机、恢复协议或 Schema 说明 |

### 8.2 建议的最小长期目录

~~~text
wiki/
├── index.md
├── overview.md
├── modules/
├── topics/
├── workflows/       # 需要时创建
├── concepts/        # 需要时创建
├── decisions/       # 有真实决策证据时创建
└── _meta/
    └── source-manifest.yaml
~~~

证据默认就近出现在相关知识页面中，使用稳定 Source ID、Revision ID 和 Adapter 原生 Locator。只有确实需要跨页复用、独立更新或机器化处理的 Claim / Evidence 才提升为独立记录。

Page-Source Map 可以作为可重建的派生索引，不应成为另一份需要人工同步的权威事实源。索引、图谱缓存和检索索引均应可从 Canonical Wiki 重建。

### 8.3 页面元数据也应减量

当前每页都重复 source_manifest_version、change_id、source_revisions、content_status 等字段，其中一部分可从 Manifest、Git 分支和引用关系推导。

目标是只保留页面自身不可推导的稳定身份与导航信息，例如 id、title、type。

只有当页面确实需要表达历史状态、适用变体或特殊范围时才增加对应字段。Candidate / accepted 的发布状态优先由 Git 分支和合并历史表达；知识是否历史适用、证据是否 stale 则应在相关知识结论处明确表达，不能混为一个页面状态。

### 8.4 哪些治理能力不应直接删除

简化元数据不等于取消证据和审核：

- 重要工程结论仍必须有精确来源版本和 Locator。
- 设计意图、当前实现和历史知识仍须保持不同视角。
- 重要冲突、推断和未知项必须明确披露。
- 候选内容仍须经过适当的质量检查和人工审核。
- 人工编辑仍须保护。
- 对高风险或外部副作用，仍需要精确绑定和安全恢复。

区别在于：普通 Git Wiki 变更优先复用 Git commit、branch、PR review 和 merge；不再默认复制一套并行的 Change State、Binding Registry 和 Publication Runtime。高风险发布或无法由 Git 保证的外部副作用，可以按需启用更严格的记录。

## 9. 分阶段实施

### P0：知识结构和对齐原型

1. 选取一个真实模块及一个跨模块 Topic。
2. 使用最新代码、独立设计文档和历史 Wiki 三类来源。
3. 生成 Module 页面、Topic 页面及必要 Workflow。
4. 建立一次性 Alignment Matrix，识别重复、互补、过期、冲突和未知。
5. 用 Chat 问题集和详细设计任务验证同一 Wiki 是否足够有用。
6. 记录实际需要的元数据，不预先迁移所有 Schema。

### P1：元数据减量与质量验证

1. 明确页面内 Evidence 引用的最小可复核格式。
2. 验证 Page-Source Map 是否能从页面引用重建；若可以，将其降为派生索引。
3. 将 Analysis Plan 限定在复杂或需要续作的任务。
4. 用 Git candidate commit / PR review 验证能否替代默认外部 Snapshot Registry。
5. 引入独立 Reviewer，重点审查遗漏、错误合并、来源冲突和知识完整性。

### P2：增量演进

1. 验证代码、设计、历史 Wiki 任一来源变化时的跨来源影响分析。
2. 仅在真实需求证明必要时引入独立 Claim / Evidence Registry 或严格发布恢复机制。
3. 根据 Web Chat 和工程设计工作流的真实检索行为优化索引和图谱。

## 10. 验收标准

- 同一个 Module 能被一个或多个 Topic 关联，且不复制整篇知识。
- Topic 能解释跨模块的真实功能路径，并链接到相关 Module / Workflow。
- 当前实现、设计意图和历史知识有独立证据，不因来源冲突而静默覆盖。
- 同一套 Wiki 能支持轻量 Chat 和深度 Engineering Design Context。
- 重要模块的知识覆盖与深度分别可评估。
- 重要 Claim 能定位到不可变来源版本和精确 Locator。
- Page-Source Map 若保留为派生索引，可以从 Canonical Wiki 重建。
- 简单 Ingest 不必创建整套任务、快照、发布和恢复记录。
- Git-backed Wiki 的常规候选、审核和发布能够优先依赖 Git commit / PR / merge。
- 只有在真实风险或外部副作用要求时，才启用额外 Registry / Recovery 机制。

## 11. 本提案不做的事情

- 不在本提案中直接更改现有 Manifest / Evidence / Page-Source Map Schema。
- 不自动迁移或删除已有 Wiki 的 _meta 文件。
- 不要求为所有 Module、Topic、Concept 或 Workflow 创建页面。
- 不新增独立 wiki-reconcile Skill。
- 不把 Query 默认改成自动写入。
- 不声称当前已经具备独立 Reviewer、Topic 图谱或在线 Wiki 专用 Adapter。

本提案通过真实模块验证后，再决定是否发布新的存储契约版本和对应迁移工具。
