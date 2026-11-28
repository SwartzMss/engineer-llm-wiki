# Architecture Decision Records

## ADR-001：以 Skill / Prompt 为首选实现形式

**状态：** v0.1.0 已接受

初始工作流完全使用可移植的 Agent Skills 和 Prompts 实现。每个操作都应聚焦且可复用。第一阶段不引入独立应用运行时或编排框架。## ADR-002：以 Process 为中心的知识模型

**状态：** 默认知识模型已由 ADR-027 替代；作为历史记录保留

将 Process 作为主要知识实体，将 System 作为跨 Process 综合层。Repository 和 Process 是不同概念，二者为多对多关系。一个仓库可以包含多个 Process；一个 Process 也可以跨越多个仓库。## ADR-003：原子化 Platform Profile

**状态：** 默认知识模型已由 ADR-027 替代；作为历史记录保留

第一阶段的 Profile 为 qnx、android 和 linux-tbox。每个 Profile 绑定 OS 和已知部署上下文。不得生成不受限制的 OS × 产品矩阵。QNX 和 Android 的产品上下文必须从真实项目中发现，不得预设为 IVI 或 TBOX。Linux-TBOX 是一个绑定后的 Profile。

Process 与 Profile 的适用关系应独立于 Repository 清单，因为同一仓库中的不同 Process 可能具有不同平台支持范围。## ADR-004：暂缓引入 AST

**状态：** 已由 ADR-018 替代

v0.1.0 的原始决策：在第一轮仅使用 Skill / Prompt 的实现中，不引入 Tree-sitter、Clang AST 或其他 AST 抽取。ADR-018 至 ADR-020 记录了后续 Tree-sitter 实验；ADR-024 又替代了这些解析器决策，并将抽取器从当前实现中移除。Clang AST 和基于编译器的语义分析仍然暂缓。## ADR-005：支持可选的 CMake Graphviz DOT

**状态：** 已由 ADR-027 替代；CMake DOT 不属于当前默认工作流

当项目使用 CMake 且能够生成具有代表性的配置时，将 CMake Graphviz DOT 作为可选的构建目标依赖证据。DOT 不能证明运行时依赖、IPC、启动顺序或调用关系。DOT 生成失败或不可用，不得阻塞无关的 Ingest 工作。## ADR-006：严格的知识质量门禁

**状态：** Review 执行模式已由 ADR-029 替代；来源证据、Lint 和人工批准要求仍然有效

要求提供来源证据、执行结构 / 溯源 Lint、在独立上下文中进行独立 LLM Review，并取得人工批准。BLOCKER 或 MAJOR 问题会阻止 PASS。数值评分不能覆盖关键事实 / 证据问题。必需检查缺失时状态为 NOT RUN，并阻止流程继续。## ADR-007：使用独立的 Private Engineering Wiki 仓库

**状态：** v0.1.0 已接受

将生成的工程知识存储在独立的 Private Git 仓库中。源码 superproject 仍然是事实来源。Wiki 更新以 Diff 形式提出，只有在人工批准并明确授权发布后才发布。## ADR-008：分离知识状态与批准状态

**状态：** v0.1.0 已接受

Claim status、Evidence status、Change Set status、LLM Review decision、Human decision 和 Publication status 相互独立。Claim 为 verified 不代表已批准；LLM PASS 不代表人工批准；批准也不代表发布。参见 docs/state-machine.md。## ADR-009: Atomic Claim-Evidence mapping

**Status:** Accepted for v0.1.0

Every material factual statement is an atomic Claim with explicit scope and links to specific Evidence records. Page-level bibliographies alone are insufficient. Evidence is pinned to repository, full commit SHA, path, locator, evidence type, and profile scope.

## ADR-010：通过 Page-Source Map 支持增量更新

**状态：** v0.1.0 已接受

维护从 Wiki 页面到 Claim ID、来源仓库 / Revision / 路径以及下游依赖页面的反向映射。当能够证明影响范围时，来源变化只使受影响的 Claims / 页面失效；否则应保守地扩大审核范围。## ADR-011：批准必须绑定精确候选快照

**状态：** v0.1.0 已接受

人工批准必须绑定精确的候选 Wiki commit 或 Diff 摘要、基础 commit、变更页面范围、Source Manifest 版本 / 摘要、相关来源 Revision、Lint 报告和 AI Review 报告。任何实质性变化都会使批准失效。发布是需要单独明确授权的操作。## ADR-012：保留人工编辑和不可变审计历史

**状态：** v0.1.0 已接受

AI 更新不得覆盖人工编辑。语义上存在重叠的变更必须停止，并交由人工解决冲突。被拒绝的候选和此前的 Review / 决策记录必须保留在审计历史中。修正已发布内容时，应创建新变更或 revert commit，不得改写历史。## ADR-013：明确表示部分失败

**状态：** 通用部分失败处理已接受；可选 CMake DOT 的行为已由 ADR-027 替代

可以分别处理相互独立的仓库，但必须报告无法访问或执行失败的范围。PARTIAL / BLOCKED 运行不得视为完整的 System 知识，也不得发布。仅仅可选 CMake DOT 失败，不应阻塞无关工作。## ADR-014：有界且可续接的仓库 Ingest

**状态：** Process 专属任务规划部分已由 ADR-027 替代；Task Record 频率已由 ADR-025 替代；Checkpoint / resume 细节已由 ADR-023 替代

Ingest 验证来源身份，围绕工程关注点规划有界 Analysis Task，只读取任务相关的来源范围，并为每个已完成或部分完成的任务持久化 Task Report。Checkpoint 仅用于多任务 / 长时间运行、执行中断或恢复场景，不作为每次短任务都必须执行的记账步骤。不得机械地按文件拆分任务。恢复时，先验证固定的来源 Revision 和 Wiki 候选 / 基础版本，再复用结果。Process Integration 优先使用持久化报告，仅在需要时定向重新读取来源。宿主原生隔离 Subagent 可以执行相互独立的 Ingest 任务；可移植默认方式仍为顺序执行。ADR-022 进一步将初始仓库发现交给 Init，并定义 Snapshot 复用。本工作流不引入自建运行时、Token 服务、数据库或 AST 依赖。## ADR-015：有界 Ingest 的顺序 Session 交接

**状态：** 已由 ADR-023 替代

大型 Ingest 运行可能超过单个模型上下文的持续时间。因此，工作流支持由新的模型上下文顺序执行多个 Session，并使用持久化 Task Report、带版本的 Checkpoint、Handoff Note 和最小 Context Pack。Skill 不假设自己能够创建新的 IDE / 聊天对话；当宿主不具备该能力时，Skill 写入交接产物、输出恢复指令，并停止等待用户开启新对话。Session Handoff 不等于 Subagent 委派，也不能作为强制独立 Review 门禁的替代方案。自动上下文压缩仍可能发生；正确性必须依赖持久化产物，而不是聊天历史。## ADR-016：可移植的 Wiki 维护与 Query Capture

**状态：** 已接受；根据 ADR-027，Process / System 页面类型为可选项

采用可配置的 LLM Wiki 模式，包含目标根目录 AGENTS.md、同步内容索引、上下文页面链接、只追加操作日志，以及明确的 Query-to-Update capture 流程。保留 Process / System 实体和来源证据门禁。固定 commit 的来源仓库作为原始来源。Query 默认只读；选择启用日志时只允许写日志；用户要求保留答案时，即使来源 commit 未变化，也要创建经过审核的候选。保留现有人工指令和历史。操作事件不能证明知识有效，也不得修改冻结的审核 / 批准快照。参见 docs/wiki-maintenance.md。## ADR-017: Repository-scoped Module and Code Knowledge Layer

**Status:** Historical; standalone workflow and snapshot portions superseded by ADR-028; optional code-knowledge concepts retained by ADR-027

This decision introduced repository-scoped implementation knowledge beneath the then-current Process model. Its source-inspection and evidence principles remain useful, but the dedicated Skill, model/provider contracts, and snapshot handoff are no longer part of the current workflow. The current rules are in ADR-027 and ADR-028.


## ADR-018：引入一方 Tree-sitter 语法抽取（初始为可选）

**状态：** 已由 ADR-024 替代；作为实现历史保留

保留 Code Analysis Skill 作为编排者和语义权威，并增加可选的一方 Tree-sitter 辅助工具，用于 C / C++ 语法抽取。使用固定版本的 Python 绑定和预构建 C / C++ Grammar wheel，仅允许二进制安装；不得编译目标项目，不引入 Clang AST、MCP 或解析器服务。

在候选 Change Set 中持久化规范化的 Component、Relation、Evidence、诊断信息、解析器 / Grammar / Extractor 版本、校验和、范围和来源 commit；默认不持久化原始 CST。语法调用点在 Skill 根据来源上下文验证目标前，必须保持 unresolved。

该初始决策当时规定：如果没有兼容的 wheel，工作流回退到有界 Skill 来源检查。ADR-019 替代了该回退策略，并将解析器设为 C / C++ 范围的必需条件。本 ADR 仅在引入 Tree-sitter 语法抽取这一点上替代 ADR-004。## ADR-019：C / C++ Code Analysis 必须通过 Tree-sitter 预检查

**状态：** 已由 ADR-020 和 ADR-024 替代

**背景：** 最初的 ADR-018 允许在 Tree-sitter wheel 不可用时，继续仅使用 Skill 进行 C / C++ 来源检查。这使结构清单依赖宿主环境设置，并允许名义上相同的 Code Analysis 运行产生明显不同的代码结构覆盖程度，却没有明确门禁。

**决策：** 只要声明的 Code Analysis 范围包含 C / C++ 源码，固定版本的 Tree-sitter Runtime、C Grammar 和 C++ Grammar 就是必需前置条件。辅助工具必须在发现文件前验证精确包版本，并初始化两种 Grammar。依赖缺失、不兼容或无法初始化时，阻止受影响 Repository 的 Code Analysis，并向用户输出安装指引。工作流不得静默安装依赖，也不得回退到仅使用 Skill 检查来源。范围内不包含 C / C++ 源码时，可以继续使用 Skill 检查来源。安装仍需用户授权，并且只使用预构建 wheel。

**影响：** 该决策建立了一致的解析器基线，但也给纯源码任务增加了环境配置成本。ADR-020 替代了强制预检查和禁止回退策略；当解析器实际被使用时，抽取格式、来源固定和溯源要求仍然有效。## ADR-020：Tree-sitter 保持可选，并坚持来源优先

**状态：** 已由 ADR-024 替代；作为实现历史保留

**背景：** 对每次 C / C++ Code Analysis 都强制要求 Tree-sitter，会在可选解析器缺失或不兼容时阻塞简单、聚焦的来源调查。Tree-sitter 提供语法观察结果，而不是基于编译器的 C++ 语义；对于每个 Process 或函数级任务，其配置成本并不合理。

**决策：**

- 所有语言（包括 C / C++）默认使用有界 Skill 来源检查。
- Tree-sitter 是可选的一方语法索引辅助工具。只有当某个具体有界任务确实能从批量符号、include 指令或语法调用点发现中获得明显收益时，才选择它。
- 不得仅仅因为范围中包含 C / C++ 文件就调用或安装 Tree-sitter。安装仍需用户明确授权，并使用固定版本的预构建离线 wheelhouse。
- 如果未选择解析器，则使用 \`analysis_method: skill_source_inspection\` 继续来源检查。如果选定的解析器不可用或执行失败，记录 \`NOT_RUN\` / \`FAILED\`，省略不存在的产物，并继续来源检查。只有依赖解析器的验收标准标记为 partial。
- 如果抽取成功，则持久化规范化产物、校验和、精确来源 commit、解析器 / Runtime / Grammar / Extractor 版本、范围、计数和诊断。解析器派生事实仍然是候选证据，必须对照来源检查。
- Source commit 不匹配或受跟踪工作区 dirty 时，仍然阻止分析，因为来源证据无法绑定到声明的 Revision。
- 不得从纯语法解析器输出推断重载解析、运行时可达性、控制流、数据流或执行顺序。

**影响：** 普通 Ingest 和 C / C++ Code Analysis 不再要求安装解析器。现有 Tree-sitter Extractor、wheelhouse、规范化 JSONL 格式和完整性测试仍可用于确实需要语法索引的任务。本决策不引入 Clang AST、目标项目构建、MCP 服务或外部分析器。## ADR-021：采用精简 Core Schema 和问题驱动抽取

**状态：** Process 专属覆盖要求部分已由 ADR-027 替代；Code Analysis Snapshot 的退役由 ADR-028 处理；Repository-first Core 假设随后由 ADR-032 和 ADR-034 替代。

**背景：** 之前的 Schema 罗列了许多有效的知识实体和工作流实体，并提供详细模板。虽然模板说明可以省略不受支持的章节，但整体模型仍可能被理解为 Init / Ingest 必须全面填充的检查清单。这会在实际工程问题尚未明确前，诱发过早抽取、不必要字段、空章节和一次性 Schema 扩张。

**决策：**

- 定义小型、稳定的核心知识层：System、Repository、Process、Claim 和 Evidence。
- 将 Module、Code Component、Code Relation、Diagram Artifact、Interface、Workflow、Platform Profile 和 Architecture Decision 视为由问题驱动的可选扩展。
- 将 Source Manifest、Page-Source Map、Code Analysis Snapshot、Change Set、Review Report、Human Decision 和可选 Task Record 保留为独立的溯源 / 工作流产物。只要它们用于保护来源身份、Process 覆盖、可追溯性、批准或发布，其正确性约束仍然严格。
- 当实际工程问题需要多个属性或结构化关系时，推导 Task-Specific Extraction Contract。该约定只在当前任务内生效，不会自动修改全局 Schema。
- 当已接受 Wiki 知识不足且固定来源可用时，允许 Query 执行有界只读来源检查。Query 绝不写入 Wiki 知识；用户要求持久化时，必须路由到 Update。
- 只有通过明确审核的变更，并建立语义、复用、证据规则、版本管理、兼容性和 Lint 影响后，才能将任务级字段或实体提升为可复用 Schema Extension。
- 保留 Source Manifest schema v2 和 LINT-015 Process 交付完整性。LINT-015 衡量每个范围内 Process 是否拥有有效页面 / 已批准的省略 / 已跟踪延期；它不要求填充每个工程主题或模板章节。

**影响：** 初始 Wiki 生成更小、更聚焦。首轮 Process 基线可以在没有用户 Prompt 的情况下生成；后续知识通过真实问题和经过验证的更新逐步增长。Claim / Evidence 质量、来源固定、Process 覆盖、独立 Review、人工批准和发布规则保持不变。参见 docs/wiki-schema.md、docs/question-driven-extraction.md、docs/claim-evidence-model.md 和 references/analysis-task-template.md。## ADR-022：由 Process 驱动基线 Ingest，并复用 Init 发现结果

**状态：** Process 驱动基线已由 ADR-027 替代；产物精简分别由 ADR-023、ADR-025 和 ADR-026 记录

**背景：** Ingest 重复执行 Init 已经完成的仓库路径发现、入口搜索和 Repository Map 构建。它的 Task、Checkpoint 和 Session 产物也可能被理解为每个小型首轮 Process 都必须承担的开销。与此同时，如果 Ingest 必须依赖用户提供问题，那么在用户尚未提出问题时，它就无法生成第一版有用的 Process Wiki。

**决策：**

- Init 负责初始仓库发现，并在 Initialization Report 中记录精简且绑定 Revision 的 Repository Discovery Snapshot。Snapshot 包含候选导航路径和映射；它不是行为证据。
- Ingest 验证并复用 Snapshot。如果 Snapshot 缺失或过期，Ingest 只针对受影响的 Repository / Process 范围执行定向发现，而不是重复完整仓库清单。
- Ingest 由 Process 驱动，而不是由用户问题触发。默认情况下，首轮为每个范围内 Process 创建一个有界基线任务，覆盖职责 / 边界、实现仓库、可见入口、已知 Profile 适用性和重要未知项。
- AI 自行推导基线问题。只有在用户要求或实质上确有必要时，才增加启动、生命周期、IPC、数据流、并发、安全、部署、Module、Class、Function 和图示分析。
- 每个已完成或部分完成任务都保留持久化 Task Report，记录精确 Claim / Evidence 和限制。精简 Checkpoint、Context Pack 和 Session Handoff 仅用于多任务 / 长时间运行 / 可续接工作或真实上下文交接；短小的一次性基线任务不应仅为记账而创建它们。
- Ingest 生成候选 Process 知识并返回工作流编排方。只有下游阶段需要时，编排方才生成 Process Coverage Report；Lint 在评估 LINT-015 前验证或刷新该报告。编排方根据请求的执行边界应用 Lint、独立 Review、Human Approval 和 Publication。
- Claim / Evidence 要求、Manifest \`wiki_coverage\`、LINT-015、来源固定和发布门禁保持不变。

**影响：** 初始知识生成成本更低且更可预测。Init 发现结果得到复用而不是重复执行；即使没有用户 Prompt 也可以进行首轮 Ingest；只有真实 Process 关注点证明有价值时，才深入理解代码。参见 \`skills/wiki-init/SKILL.md\`、\`skills/wiki-ingest/SKILL.md\`、\`docs/context-management.md\` 和 \`references/init-report-template.md\`。## ADR-023：Ingest 任务状态以报告为依据，移除 Session 生命周期

**状态：** 已由 ADR-026 替代

**背景：** 顺序 Session Handoff 在普通 Ingest 外又增加了一层工作流：Session ID、Checkpoint、Context Pack、Handoff Note 和恢复顺序。这些产物重复记录了 Analysis Plan、Task Report 和 Ingestion Report 已经表示的进度，同时还暗示可移植 Skill 无法控制的宿主对话生命周期能力。

**决策：**

- 移除 Ingest Session 模型、Checkpoint 模板、Context Pack 模板、Session Handoff 模板和相关恢复协议。
- 为每个已完成或部分完成的 Analysis Task 保留一份持久化 Task Report。Ingestion Report 记录任务状态、缺口和下一步操作。
- 如果执行中断，保存部分 Task Report 和 Ingestion Report。后续调用重新验证 Source Manifest Revision 和 Wiki 基础版本，然后只继续报告中未完成的任务。
- 不为 Ingest 创建独立 Session ID、上下文交接产物或 Checkpoint 文件。
- 保留发布进度记录及其事务检查点。它们用于保护 Git 发布的幂等性，与模型上下文生命周期无关。
- 保留用于独立 Review 的强制隔离 Subagent。移除 Ingest Session Handoff 不代表允许使用手动或同上下文 Review。

**影响：** Ingest 工作流产物更少，也不再存在人为设置的 Session 生命周期。Task Report 仍然是发现和续接的持久记录。发布安全和独立 Review 隔离要求保持不变。## ADR-024：暂缓解析器和 AST 抽取，使用有界来源检查

**状态：** 被 ADR-028 部分替代；解析器 / AST 暂缓策略仍然有效

**背景：** 可选 Tree-sitter 实验引入了解析器 Runtime、C / C++ Grammar wheel、安装器、Extractor、规范化解析器产物、解析器感知 Lint、CI 和测试。在项目尚未证明解析器输出能实质性改善 Process Wiki 质量之前，这些设施增加了维护和配置成本。Tree-sitter 提供的是语法观察结果，不是基于编译器的 C++ 语义。

**决策：**

- 从当前仓库移除一方 Tree-sitter Extractor、离线 wheelhouse、安装器、依赖清单、解析器专属产物 Schema、解析器感知 Lint 规则、CI 工作流和解析器测试。
- 所有语言（包括 C / C++）都只使用有界 Skill 来源检查作为内置 Code Analysis 方法。
- 当仓库 / 问题确实需要时，保留可选的仓库范围 Module、Component、Relation 和 Diagram 知识；发现必须基于实际检查的来源和精确 Evidence Locator。
- 不要求外部分析器。如果明确使用派生分析工具，应将其输出视为补充证据，并对照原始来源验证重要发现。
- Clang AST、基于编译器的语义抽取和目标项目编译继续暂缓。

**影响：** 当前工作流不再依赖解析器安装、Grammar、解析器产物或独立代码分析。来源检查由 Ingest 和 Query 直接执行。此前专用的 Snapshot / Provider 工作流由 ADR-028 退役。## ADR-025: Make the Analysis Plan the task registry and fold Process coverage into Lint

**Status:** Partially superseded by ADR-027 for Process coverage and LINT-015; Analysis Plan simplification remains historical context for ADR-026

**Context:** The default Ingest path produced an Analysis Plan, a separate task definition/report for each task, an Ingestion Report, and a Process Coverage Report. These artifacts repeated information already owned by the Source Manifest, Process pages, Claim/Evidence records, Page-Source Map, and Lint Report. Requiring a Task Report for every completed baseline task made ordinary Ingest more administrative than analytical.

**Decision:**
- The Source Manifest remains the sole authority for Process inventory and `wiki_coverage`; the Change Set remains the sole authority for `process_coverage_scope`.
- The Analysis Plan is the sole task registry. It lists only in-scope tasks and records one task status: `pending`, `in_progress`, `complete`, `partial`, or `blocked`. It does not duplicate the full Manifest inventory or Change Set scope.
- Completed task findings are persisted directly in canonical Process/Module pages and Claim/Evidence records. The Analysis Plan links those outputs; completed tasks do not require separate Task Reports.
- A Detailed Task Record is optional and reserved for partial/blocked/interrupted work or complex tasks whose extraction contract or supplemental findings are not represented in canonical outputs.
- The Ingestion Report is a concise run summary with gaps and next actions. It does not duplicate the full task registry, Process inventory, Claim/Evidence contents, Process coverage table, or gate results.
- LINT-015 computes coverage directly from the Manifest, Change Set scope, Analysis Plan, Process pages, omission decisions, Page-Source Map, and discovery record. Its per-Process inventory and selected-scope / manifest-wide results are embedded in the Lint Report; the standalone Process Coverage Report is removed.
- Preserve Manifest schema v2, reverse Process coverage validation, Claim/Evidence traceability, source revision binding, independent Review, human approval, and publication safeguards.

**Consequences:** A normal Ingest run has one task registry and one concise run summary. Canonical knowledge records carry completed findings; optional Task Records preserve only work that cannot be represented there. LINT-015 remains strict while producing one authoritative coverage report inside Lint.


## ADR-026：将 Ingest 运行报告合并到 Analysis Plan

**状态：** 已接受 Analysis Plan 作为运行 / 任务记录；Process 专属细节已由 ADR-027 替代

**背景：** ADR-025 已将 Analysis Plan 设为唯一任务登记表，并将详细 Task Record 设为可选，但仍保留单独的 Ingestion Report 用于运行摘要和续接。Plan 已经管理任务状态、输出引用、缺口和下一步操作。维护第二个文件来记录运行结果，并重复保存缺口 / 下一步操作，只会增加写入和读取步骤，并没有引入独立事实来源。

**决策：**

- 将 Analysis Plan 设为唯一的 Ingest 任务登记表、运行级摘要和常规续接记录。
- 在 Analysis Plan 中增加执行耗时、Source / 发现摘要、生成页面和 Claim / Evidence 数量、缺口以及建议的下一步操作。Run outcome 在 Change Set 中保留为唯一事实来源。
- 任务计数从任务登记表推导，不存储重复计数。
- Detailed Task Record 保持可选，只用于任务级抽取约定，或无法保存在规范页面和 Analysis Plan 中的部分 / 阻塞 / 中断发现。
- 删除独立 Ingestion Report 模板、Change Set 报告引用，以及所有要求创建或读取 Ingestion Report 的 Skill / 文档约定。
- 当 Init、Ingest、Update、Lint、Review、Human Decision 和 Publication 具有不同生命周期或权限时，仍然保留各自独立记录。跨来源综合记录在 Ingest 内部，不作为独立操作。
- Change Set 仍然是来源 Revision、Wiki 基础版本和 Process 覆盖范围的权威记录；Source Manifest 仍然是 Process 清单和交付处置的权威记录。

**影响：** 正常 Ingest 运行只生成一份 Analysis Plan 和规范知识输出。续接时读取 Plan，以及它引用的可选 Task Record 即可。运行级报告不再重复任务状态、缺口或下一步操作。Claim / Evidence、LINT-015、独立 Review、人工批准和发布保护措施保持不变。## ADR-027：采用 Repository-first 的 Code Wiki 模型

**状态：** 已被 ADR-032 和 ADR-034 部分替代：Repository-first 不再是共享 Core / 产品边界；移除强制 Process 覆盖和 Process 专属 Schema 要求的决策仍然有效。

**背景：** 原始设计假设项目属于以 Process 为中心的嵌入式 / 系统工程场景，采用固定平台集合、Repository-to-Process 映射、Process 覆盖处置，以及以 System 综合为主要知识模型。这种专门化引入了普通代码仓库并不需要的强制发现、Schema、任务和 Lint 门禁，降低了 Wiki 的可移植性。

**决策：**

- 默认以固定 commit 的源 Repository 作为分析边界和 Init / Ingest 的默认单元。
- 默认知识记录采用 Page、Claim、Evidence 和 Page-Source Map。
- Module、Component、Process、System、Interface、Workflow、Platform Profile、Relation 和 Diagram 都是可选扩展，只有代码 / 问题证明其有用时才创建。
- 移除强制 Process 发现、Repository-to-Process 和 Process-to-Profile 映射、逐 Process 基线任务 / 页面、Process 省略批准、\`wiki_coverage\`、\`process_coverage_scope\` 和 LINT-015。
- 新工作使用 Schema v3 的仓库身份 / Revision 清单，替代 Schema v2 的 Process 清单 Manifest。现有 Schema v2 Manifest 保留为历史输入，可以用于溯源读取；除非用户要求，否则不强制迁移。
- 保留 Claim / Evidence 可追溯性、Page-Source Map、增量失效、Lint、独立 Review、人工批准和显式发布。
- **2026-11-28 已被后续决策替代：** 删除独立 Integrate Skill。跨仓库综合作为 Ingest 内部的有界任务；更深入的来源检查仍然内置于 Ingest 和 Query。只有跨仓库问题或架构需求确实有理由时，才创建高层架构页面。

**影响：** 普通单仓库无需虚构 Process / System / 平台分类体系，就可以完成初始化、理解、查询和维护。完整性根据用户声明的仓库 / 任务范围和验收标准评估，而不是穷举实体。现有 Process 导向 Wiki 内容仍可作为可选的历史 / 领域知识读取。## ADR-028：将代码调查整合到 Ingest 和 Query

**状态：** 对 Code Profile 的来源调查已接受；共享 Source / Profile 工作流边界由 ADR-032 和 ADR-034 规定。

**背景：** 独立的 Code Analysis Skill、模型、Provider 契约、Snapshot 和报告重复了普通仓库理解与工程问答本来就需要的能力，也在来源调查和 Wiki 生成之间引入了不必要的交接。

**决策：**

- 将有界来源检查作为 Ingest 和 Query 的内置能力；不再暴露独立 Code Analysis Skill 或路由。
- Ingest 从仓库目的、主要结构、入口和主要执行 / 数据路径开始；只有在有帮助时，才跟进相关符号、调用者 / 被调用者、配置、测试、状态、资源、并发或错误路径。
- Query 优先检索已接受的 Wiki 知识；如果 Wiki 不足，或问题要求实现级验证，则直接检查固定版本的来源。Query 默认只读。
- Update 直接针对新的固定来源 Revision 重新验证受影响 Claims 和可选知识页面；不再需要单独的分析快照或交接。
- Module、Component、Relation 和 Diagram 保留为可选 Wiki 概念。重要事实通过普通 Claims、Evidence 和 Page-Source Map 条目记录。
- 删除独立 Code Analysis Skill、模型 / Provider 契约和专用 Snapshot / 报告模板。不要求 AST、解析器、编译器或外部分析器基础设施。
- 如果明确使用外部分析工具，则在 Evidence 记录中将其名称 / 版本和产物 Locator 作为可选派生工具来源信息记录；原始来源仍然是权威依据。

**影响：** 代码调查仍然属于 Code Profile 的 Ingest、Query 和 Update 工作。这并不意味着 Repository 成为共享 Core 边界；根据 ADR-032 和 ADR-034，Core 仍然与来源类型无关。## ADR-029：同上下文 AI Review 与明确的人工批准

**状态：** 已接受

**背景：** 早期 Review 契约要求通过全新且隔离的 Subagent 调用执行 Review。当前实现以 Skill / Prompt 为先，不假设 IDE 宿主能够创建另一个对话或证明上下文隔离。强制 Subagent 的要求因此与当前入口 Skill 和 Review Skill 相矛盾，而同上下文 AI Review 已经成为文档规定的默认模式。

**决策：**

- 必需 Lint PASS 后，当前 Coding Agent 在生成时使用的同一个对话 / 上下文中，有意执行 AI Review 阶段。
- 不要求或自动委派 Subagent、第二个对话、单独模型调用、外部编排服务或上下文隔离能力。
- AI Review 必须重新打开精确候选、固定版本的来源证据、相关已接受页面和此前发现。它必须挑战生成结论，而不是重复生成摘要。
- 每份 AI Review 报告记录 \`review_mode: same_context_self_review\`、\`same_context_as_generation: true\` 和 \`independent_verification: false\`。必须披露这是自我审核，不得声称独立验证。
- 如果用户要求 AI Review 但未执行，或报告未通过范围 / 快照校验，则记录执行状态为 \`NOT_RUN\` 或 \`INVALID\`，决策保持 null，Change Set 保持 \`pending_llm_review\`，并阻止流程继续。
- Human Review / Approval 仍然是针对精确绑定 Change Set 的独立必需决策。AI Review PASS 绝不代表批准或授权发布。
- Lint、AI Review、Human Approval 和 Publication 之间仍然必须使用 Snapshot Binding 保证候选 / 来源身份精确一致。快照完整性不代表审核者独立。
- 将此前 ADR 文本保留为决策历史。本 ADR 是当前 Review 执行模式的权威决策。

**影响：** 默认工作流可以在不同 IDE 宿主中移植，不依赖多 Agent 编排。它保留有意的语义挑战、重新打开证据、不可变快照绑定和人工治理，同时准确披露同上下文 Review 的局限。## ADR-030：通用仓库优先的产品范围

**状态：** 共享 Core 和产品范围已由 ADR-032 和 ADR-034 替代；其中 Code Profile 专属的仓库分析指导仍保留在 Code Profile 中。

**背景：** 初始项目围绕特定嵌入式 / 汽车工程环境设计。固定操作系统集合、Process / System 架构、平台 Profile、多仓库预期和构建系统示例，都不是可复用 Code Wiki Skill 的普遍要求。ADR-027 已经建立 Repository-first 知识模型；本 ADR 进一步明确通用产品和验证范围。

**决策：**

- 当前工作流面向任意软件仓库，不受编程语言、框架、构建系统、操作系统、运行时模型、部署拓扑或行业限制。
- 固定 commit 的单个源仓库是默认且足以支持 Init、Ingest、Query、Update 和首轮 POC 的范围。
- 多仓库、Git submodule、生成产物、配置变体和跨仓库综合都是条件性能力。只有当选定仓库和任务确实需要时才使用；不得将它们设为前置条件。
- 默认知识模型保留 Repository、Page、Claim、Evidence 和 Page-Source Map。不要求 Process、System、Platform Profile 或任何其他领域专属分类体系。只有代码和问题能够证明其长期价值时，才引入可选概念。
- POC 验收标准不得要求固定仓库数量、完整架构 / System Wiki、穷举模块清单或预定义领域问题。
- 根据选定仓库的真实目的和主要代码路径、证据可追溯性、Query 实用性，以及现有 Lint / 同上下文 AI Review / 人工批准 / 发布边界验证实用性。
- 保留此前专门化 ADR 和 Changelog 条目作为历史设计记录。它们不构成当前要求；ADR-027 至 ADR-030 描述历史 Code Wiki 方向，ADR-032 至 ADR-034 定义当前共享 Core / Source / Profile 方向。

**影响：** 有代表性的单仓库 POC 就可以验证核心工作流，无需人为制造跨仓库架构或平台元数据。只有具体用例证明有价值时，才引入额外范围。## ADR-031：将 code-wiki-lint 设为唯一质量检查入口

**状态：** 面向用户的 Skill 命名已由 ADR-034 替代；确定性检查 + 同上下文 AI Review 的单一门禁仍然有效。

**背景：** 工作流将确定性 Lint 和同上下文 AI Review 暴露为独立 Skills 和独立报告。用户必须理解并协调两个内部质量阶段，尽管它们都在同一个 Agent 上下文中运行、检查同一个冻结候选、保持只读，并共同组成一个必需质量门禁。这种拆分增加了调用和报告重复，却没有提供审核者独立性。

**决策：**

- 保留 code-wiki-lint 作为唯一面向用户的质量检查 Skill。
- 先运行确定性结构 / 溯源检查。只有在它们 PASS 后，才在同一次调用中自动执行同上下文 AI Review 阶段。
- 保留各阶段独立的结果，以及 AI Review 决策 / 执行状态，但将所有发现、元数据、范围、限制和建议合并到一份 Lint Report。
- 将 AI Review 检查清单保留为 Lint Skill 内部使用的参考资料。删除独立 code-wiki-review Skill、AI Review 任务调用模板和独立 AI Review 报告模板。
- 可以明确要求只执行确定性检查以进行诊断，但这不代表整体质量门禁 PASS，也不能进入人工批准或发布。
- 候选 / 来源发生任何实质性变化，都必须重新执行一次完整 Lint 调用，包括两个阶段。
- 人工批准和显式发布授权仍然是独立的必需操作。AI Review PASS 绝不代表批准或发布候选。

**影响：** 用户只需调用一个 Skill，并收到一份报告。两种检查仍然在报告中逻辑区分且结果可见，但工作流不再暴露独立 Review Skill 或报告产物。ADR-029 仍然是同上下文 AI Review 行为的权威依据；本 ADR 只替代其独立调用 / 报告打包方式。## ADR-032：采用来源无关的 Core 记录模型

**状态：** 已接受；ADR-033 仅替代旧版本兼容和迁移条款

**背景：** ADR-027 和 ADR-030 将 Repository 设为当时仅支持 Code 的产品默认分析边界。现在项目正在扩展为支持多种工程来源和 Knowledge Profile。如果将 \`repository_id\`、\`commit\` 和 \`path\` 保留为强制 Core 字段，就会让未来每个 Adapter 都继承 Git 语义。在没有兼容方案的情况下直接替换它们，也会使现有 Wiki 工作区、Evidence、Page-Source Map 和批准绑定失效。

**决策：**

- 将共享知识模型与来源专属的访问 / 解释分离：
  - **Wiki Core** 负责 Pages、Claims、Evidence、Source Manifest、Page-Source Map、Change Sets、质量门禁、人工决策和发布。
  - **Source Adapter** 负责逻辑 Source 身份、不可变 Revision 解析、抽取、来源原生 Locator 和变更检测。
  - **Knowledge Profile** 负责领域问题、可选概念、关系和抽取指导。
- 使用 \`source_id\`、\`revision_id\` 和 Adapter 定义的 \`locator\` 作为共享溯源结构。Core 不强制固定来源类型列表、文件格式白名单、解析器或 Locator 枚举。
- 新 Wiki 工作区使用 Source Manifest Schema v4、Evidence Schema v2 和 Page-Source Map Schema v2。
- 原始旧版本兼容决策（已由 ADR-033 替代）：将面向 Repository 的 Manifest v3、无版本的旧 Evidence 结构和 Page-Source Map v1 保留为受支持模式。此内容仅作为历史背景，不代表当前支持行为。
- 原始迁移决策（已由 ADR-033 替代）：通过候选 Change Set 迁移旧工作区，并保留 Source ID、Revision ID、Claim ID、Evidence ID、已接受历史和人工编辑。
- 当前可执行 Adapter 仍然只有 Git。Git 完整 commit SHA 和仓库相对路径属于 Git Adapter 语义，不是通用 Core 字段。该 Schema 变化不意味着非 Git Adapter 已经存在。
- Repository、Module、Component 和 \`scope_type: repository\` 等现有 Code Profile 概念仍然有效。它们是领域概念，不定义共享 Core 溯源 Schema。

**影响：** 来源无关的 Core 可以支持多种来源类型，同时不改变当前仅支持 Git 的运行时边界，也不会过早选择具体来源格式、解析器或大型通用领域 Schema。当前只支持 Manifest v4 / Evidence v2 / Page-Source Map v2；根据 ADR-033，V3 旧工作区不受支持，也没有迁移路径。本 ADR 替代 ADR-030 中默认 Core 数据模型的选择；ADR-030 的 Code Profile 指导仍在 Code Profile 内有效。## ADR-033：在首次 Wiki 部署前采用唯一规范 Source Model

**状态：** 已接受

**背景：** ADR-032 正确地将来源无关 Core 与 Source Adapter、Knowledge Profile 分离，但同时引入了 V3 旧版本读取模式和明确的 V3 到 V4 迁移路径，以保护假设中可能存在的 Wiki 工作区。通用 \`llm-wiki\` 工作流尚未被用于创建生产 Wiki 工作区。维护一条未使用的兼容路径，会给 Init、Ingest、Query、Update、Lint、模板和测试增加分支，却没有保护真实用户数据。

**决策：**

- 使用唯一规范存储代际：Source Manifest Schema v4、Evidence Schema v2 和 Page-Source Map Schema v2。
- 删除 V3 旧版本读取器、旧字段别名、双模式工作流分支、V3 到 V4 迁移说明，以及仅用于兼容的测试。
- 将缺失、不受支持或不匹配的 Schema 代际视为 INVALID。Skills 停止并报告有问题的产物；不得猜测、修复、转换或回退到其他代际。
- 保留当前 \`schema_version\` 字段和值（4 / 2 / 2）。它们标识规范记录格式，不代表支持更早代际。
- 只要 Evidence 或已接受 Wiki 历史仍依赖某个不可变 Source Revision ID 和历史 Revision 引用，就必须保留它们。来源 Revision 溯源不是旧 Schema 兼容。
- 只有在真实工作区已被采用或存在外部消费者时，才重新考虑向后兼容；并且必须作为独立明确决策，提供具体 Fixture 和验收标准。

**影响：** 可执行 Skills 和存储契约只有一条路径，不再区分旧版本 / 当前版本。不提供 V3 到 V4 迁移。首次正式采用前，旧格式测试数据应按规范契约重新创建，而不是通过生产兼容代码支持。本 ADR 仅替代 ADR-032 的旧版本兼容和迁移条款；ADR-032 的 Core / Adapter / Profile 分离及来源无关溯源模型仍然有效。## ADR-034：将 Source / Profile 作为共享工作流契约

**状态：** 已接受

**背景：** 仓库已从 Code Wiki 产品转变为来源无关的 Engineering Wiki。共享 Core 和存储记录已经与来源类型无关，共享 Ingest / Query / Update / Lint Skills 也会根据用户目标选择 Knowledge Profile。然而，剩余的 Init 入口、兼容包装、操作文档、模板和验收测试仍然暴露 Code-first 命名或历史假设。项目尚未部署生产 Wiki 工作区，因此保留这些别名只会增加歧义，并不能保护已采用的数据。

**决策：**

- 将 Source 和 Knowledge Profile 作为共享工作流的两个独立维度。Source Adapter 决定如何识别、版本化、读取和定位来源；Profile 决定理解和抽取哪些工程知识。
- 面向用户的工作流 Skill 固定为五个：\`wiki-init\`、\`wiki-ingest\`、\`wiki-query\`、\`wiki-update\` 和 \`wiki-lint\`。将基于 Git 的 Init 入口重命名为 \`wiki-init\`；它初始化当前支持的 Git Adapter，不代表非 Git Adapter 已存在。
- 删除通用化之前的 \`code-wiki-*\` 兼容入口，不再维护重复名称。新的 Prompt、示例和测试只使用共享的 \`wiki-*\` 路径。
- 保留 \`code\`、\`spec-design\` 和 \`architecture-synthesis\` 作为 Knowledge Profile。根据知识目标选择，而不是根据 Source 类型、路径或文件扩展名选择。Code 专属的仓库页面约定仍属于 Code Profile，不得成为共享 Core 要求。
- 允许一个 Git Source 同时包含实现、需求、设计文档、测试和配置。任务需要多个视角时，可以对同一个 Source / Revision 应用多个 Profile；但必须保持各自 Claims 和 Evidence 的语义区别。
- 明确当前可执行边界：Git 是唯一已实现的 Source Adapter。独立非 Git 文档 / 媒体 Source 在对应 Adapter 实现并验证前仍不受支持。本次清理不增加 Adapter、解析器、文件格式白名单、服务或运行时。
- 让操作文档、模板、Fixture 和人工验收矩阵与本契约保持一致。保留已被替代的 ADR 和 Changelog 条目作为历史记录，但必须明确标记其已被替代。

**影响：** 仓库提供统一的 Source / Profile 工作流，不再保留旧 Code Wiki 别名。用户可以初始化一次 Git Source，再根据需要使用共享 Skills 和 Code、Spec / Design 或 Architecture Synthesis。只要宿主能够读取、Git Adapter 能够定位，Git 中存储的文档就可以参与分析；独立外部文档仍然超出当前已实现的运行时边界。