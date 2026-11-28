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


## ADR-026: Consolidate Ingest run reporting into the Analysis Plan

**Status:** Accepted for the Analysis Plan as the run/task record; Process-specific details superseded by ADR-027

**Context:** ADR-025 made the Analysis Plan the sole task registry and made detailed Task Records optional, but retained a separate Ingestion Report for run summaries and continuation. The Plan already owns task status, output references, gaps, and next actions. Maintaining a second file for run outcome and a second copy of gaps/next actions adds a write and read step without introducing a distinct source of truth.

**Decision:**
- Make the Analysis Plan the sole Ingest task registry, run-level summary, and normal continuation record.
- Add execution timing, Source/discovery summary, generated page and Claim/Evidence counts, gaps, and proposed next action to the Analysis Plan. Keep run outcome in the Change Set as its single source of truth.
- Derive task counts from the task registry; do not store duplicate counts.
- Keep Detailed Task Records optional and limited to task-specific extraction contracts or partial/blocked/interrupted findings that cannot be preserved in canonical pages and the Analysis Plan.
- Remove the standalone Ingestion Report template, Change Set report references, and all Skill/documentation requirements to create or consume an Ingestion Report.
- Keep Init, Ingest, Update, Lint, Review, Human Decision, and Publication records separate where they have distinct lifecycle or authority. Cross-source synthesis is recorded within Ingest rather than as a separate operation.
- Preserve the Change Set as the authority for source revisions, Wiki base, and Process coverage scope; preserve the Source Manifest as the authority for Process inventory and delivery disposition.

**Consequences:** A normal Ingest run produces one Analysis Plan plus canonical knowledge outputs. Continuation requires reading the Plan and only those optional Task Records it references. Run-level reporting no longer duplicates task state, gaps, or next actions. Claim/Evidence, LINT-015, independent Review, human approval, and publication safeguards are unchanged.


## ADR-027: Adopt a repository-first Code Wiki model

**Status:** Partially superseded by ADR-032 and ADR-034: Repository-first is no longer the shared Core / product boundary; removal of mandatory Process coverage and Process-specific schema requirements remains current.

**Context:** The original design assumed a process-oriented embedded/system project, with a fixed platform set, Repository-to-Process mappings, Process coverage dispositions, and System synthesis as the primary knowledge model. That specialization adds mandatory discovery, schemas, tasks, and Lint gates that are unnecessary for an ordinary code repository and makes the Wiki less portable.

**Decision:**
- Make a source Repository at a pinned commit the default analysis boundary and default unit of Init/Ingest.
- Make Page, Claim, Evidence, and Page-Source Map the default knowledge records.
- Treat Module, Component, Process, System, Interface, Workflow, Platform Profile, Relation, and Diagram as optional extensions created only when the code/question justifies them.
- Remove mandatory Process discovery, Repository-to-Process and Process-to-Profile mappings, per-Process baseline tasks/pages, Process omission approvals, wiki_coverage, process_coverage_scope, and LINT-015.
- Replace the schema-version-2 Process inventory Manifest with schema-version-3 repository identity/revision inventory for new work. Existing schema-version-2 manifests remain historical input and may be read for provenance; do not force-migrate them unless a user requests it.
- Keep Claim/Evidence traceability, Page-Source Map, incremental invalidation, Lint, independent Review, human approval, and explicit publication.
- Superseded on 2026-11-28: remove the separate Integrate Skill. Cross-repository synthesis is a bounded task within Ingest; deeper source inspection remains built into Ingest and Query. A higher-level architecture page is created only when a cross-repository question or architecture need justifies it.

**Consequences:** A single ordinary repository can be initialized, understood, queried, and maintained without inventing a Process/System/platform taxonomy. Completeness is evaluated against the user's declared repository/task scope and acceptance criteria, not exhaustive entity enumeration. Existing Process-oriented Wiki content remains readable as optional historical/domain knowledge.


## ADR-028: Fold code investigation into Ingest and Query

**Status:** Accepted for Code Profile source investigation; the shared Source / Profile workflow boundary is governed by ADR-032 and ADR-034.

**Context:** A separate Code Analysis Skill, model, provider contract, snapshot, and report duplicated capabilities already required by ordinary repository understanding and engineering Q&A. It also introduced an unnecessary handoff between source investigation and Wiki generation.

**Decision:**
- Make bounded source inspection a built-in capability of Ingest and Query; do not expose a separate Code Analysis Skill or route.
- Ingest starts with repository purpose, major structure, entry points, and main execution/data paths, then follows relevant symbols, callers/callees, configuration, tests, state, resource, concurrency, or error paths only when useful.
- Query retrieves accepted Wiki knowledge first and inspects the pinned source directly when the Wiki is insufficient or the question requires implementation-level verification. Query remains read-only by default.
- Update revalidates affected Claims and optional knowledge pages directly against the new pinned source revision; no separate analysis snapshot or handoff is required.
- Keep Module, Component, Relation, and Diagram as optional Wiki concepts. Record material facts through ordinary Claims, Evidence, and Page-Source Map entries.
- Remove the standalone Code Analysis Skill, model/provider contracts, and dedicated snapshot/report templates. Do not require AST, parser, compiler, or external analyzer infrastructure.
- If an external analysis tool is explicitly used, record its name/version and artifact locator as optional derived-tool provenance in the Evidence record; original source remains authoritative.

**Consequences:** Code investigation remains part of the Code Profile's Ingest, Query, and Update work. This does not make Repository the shared Core boundary; the Core remains source-neutral under ADR-032 and ADR-034.


## ADR-029: Same-context AI Review with explicit human approval

**Status:** Accepted

**Context:** The earlier Review contract required a fresh isolated Subagent invocation. The current implementation is Skill/Prompt-first and does not assume that an IDE host can create another conversation or prove context isolation. The mandatory Subagent requirement therefore contradicted the current entry Skill and Review Skill, while the same-context AI Review mode had already become the documented default.

**Decision:**
- After a required Lint PASS, the current Coding Agent performs a deliberate AI Review phase in the same conversation/context used for generation.
- Do not require or automatically delegate a Subagent, second conversation, separate model invocation, external orchestration service, or context-isolation capability.
- The AI Review must re-open the exact candidate, pinned source evidence, relevant accepted pages, and prior findings. It must challenge generation conclusions rather than repeat the generation summary.
- Every AI Review report records `review_mode: same_context_self_review`, `same_context_as_generation: true`, and `independent_verification: false`. It must disclose that it is a self-review and must not claim independent verification.
- If AI Review is requested but not performed or its report fails scope/snapshot validation, record execution as `NOT_RUN` or `INVALID`, leave the decision null, keep the Change Set at `pending_llm_review`, and block progression.
- Human Review/Approval remains a separate mandatory decision on the exact bound Change Set. AI Review PASS never approves or authorizes publication.
- Snapshot Binding remains mandatory for exact candidate/source identity across Lint, AI Review, Human Approval, and Publication. Snapshot integrity does not imply reviewer independence.
- Retain earlier ADR text as decision history. This ADR is authoritative for the current Review execution mode.

**Consequences:** The default workflow is portable across IDE hosts and does not depend on multi-agent orchestration. It preserves deliberate semantic challenge, evidence reopening, immutable snapshot binding, and human governance while accurately disclosing the limits of same-context review.

## ADR-030: General-purpose repository-first product scope

**Status:** Superseded by ADR-032 and ADR-034 for shared Core and product scope; its Code Profile-specific repository analysis guidance remains within the Code Profile.

**Context:** The initial project was shaped around a particular embedded/automotive engineering environment. Its fixed operating-system set, Process/System architecture, platform profiles, multi-repository expectations, and build-system examples are not representative requirements for a reusable Code Wiki Skill. ADR-027 already established Repository-first knowledge; this ADR makes the general-purpose product and validation scope explicit.

**Decision:**
- Design the current workflow for arbitrary software repositories, regardless of programming language, framework, build system, operating system, runtime model, deployment topology, or industry.
- A single source repository at a pinned commit is the default and is sufficient for Init, Ingest, Query, Update, and a first end-to-end POC.
- Multiple repositories, Git submodules, generated artifacts, configuration variants, and cross-repository synthesis are conditional capabilities. Use them only when the selected repository and task actually require them; never make them prerequisites.
- Keep Repository, Page, Claim, Evidence, and Page-Source Map as the default knowledge model. Do not require Process, System, Platform Profile, or any other domain-specific taxonomy. Optional concepts may be introduced only when the code and question justify durable value.
- Do not require a fixed number of repositories, a complete architecture/System Wiki, exhaustive module inventories, or predefined domain-specific questions in POC acceptance criteria.
- Validate usefulness against the selected repository's real purpose and main code paths, evidence traceability, query usefulness, and the existing Lint / same-context AI Review / human approval / publication boundaries.
- Preserve prior specialized ADRs and Changelog entries as historical design records. They do not impose current requirements; ADR-027 through ADR-030 describe the historical Code Wiki direction, while ADR-032 through ADR-034 define the current shared Core / Source / Profile direction.

**Consequences:** A representative single-repository POC can validate the core workflow without manufacturing cross-repository architecture or platform metadata. Additional scope is introduced only when a concrete use case demonstrates its value.

## ADR-031: Make code-wiki-lint the single quality-check entry point

**Status:** Superseded by ADR-034 for user-facing Skill naming; the single deterministic + same-context AI Review gate remains current.

**Context:** The workflow exposed deterministic Lint and same-context AI Review as separate Skills and separate reports. Users had to understand and coordinate two internal quality phases even though both ran in the same Agent context, inspected the same frozen candidate, were read-only, and formed one mandatory quality gate. This duplicated invocation and reporting without providing reviewer independence.

**Decision:**
- Keep code-wiki-lint as the only user-facing quality-check Skill.
- Run deterministic structural/provenance checks first. Only after they PASS, automatically run the same-context AI Review phase in the same invocation.
- Preserve separate phase results and the AI Review decision/execution states, but consolidate all findings, metadata, scope, limitations, and recommendations into one Lint Report.
- Keep the AI Review checklist as an internal reference used by the Lint Skill. Remove the standalone code-wiki-review Skill, AI Review task-invocation template, and separate AI Review report template.
- A deterministic-only diagnostic run may be explicitly requested, but it is not an overall quality-gate PASS and cannot proceed to human approval or publication.
- Any material candidate/source change requires a new complete Lint invocation, including both phases.
- Human approval and explicit publication authorization remain separate mandatory actions. AI Review PASS never approves or publishes a candidate.

**Consequences:** Users invoke one Skill and receive one report. The two kinds of checking remain logically distinct and independently visible in that report, while the workflow no longer exposes a separate Review Skill or report artifact. ADR-029 remains authoritative for same-context AI Review behavior; this ADR supersedes its separate invocation/report packaging only.

## ADR-032: Adopt a source-neutral Core record model

**Status:** Accepted; ADR-033 supersedes only the legacy compatibility and migration provisions

**Context:** ADR-027 and ADR-030 made Repository the default analysis boundary for the then Code-only product. The project is now being generalized to support multiple kinds of engineering sources and Knowledge Profiles. Keeping `repository_id`, `commit`, and `path` as mandatory Core fields would make every future Adapter inherit Git semantics. Replacing them without a compatibility plan would also invalidate existing Wiki workspaces, Evidence, Page-Source Maps, and approval bindings.

**Decision:**

- Separate the shared knowledge model from source-specific access and interpretation:
  - **Wiki Core** owns Pages, Claims, Evidence, Source Manifest, Page-Source Map, Change Sets, quality gates, human decisions, and publication.
  - **Source Adapters** own logical Source identity, immutable Revision resolution, extraction, source-native Locators, and change detection.
  - **Knowledge Profiles** own domain questions, optional concepts, relationships, and extraction guidance.
- Use `source_id`, `revision_id`, and Adapter-defined `locator` as the shared provenance envelope. The Core does not impose a fixed source-kind list, file-format allowlist, parser, or locator enum.
- New Wiki workspaces use Source Manifest schema v4, Evidence schema v2, and Page-Source Map schema v2.
- Original legacy compatibility decision (superseded by ADR-033): preserve the repository-oriented Manifest v3, unversioned legacy Evidence shape, and Page-Source Map v1 as a supported mode. This is historical context only; it is not current supported behavior.
- Original migration decision (superseded by ADR-033): migrate a legacy workspace through a candidate Change Set while preserving Source IDs, Revision IDs, Claim IDs, Evidence IDs, accepted history, and human edits.
- The currently executable Adapter remains Git. Git full commit SHAs and repository-relative paths are Git Adapter semantics, not universal Core fields. Non-Git Adapters are not implied by this schema change.
- Existing Code Profile concepts such as Repository, Module, Component, and `scope_type: repository` remain valid domain concepts. They do not define the shared Core provenance schema.

**Consequences:** The source-neutral Core can support multiple source types without changing the current Git-only runtime boundary or prematurely selecting concrete source formats, parsers, or a large universal domain schema. Only Manifest v4 / Evidence v2 / Page-Source Map v2 are supported; V3 legacy workspaces are unsupported and no migration path is provided, as decided by ADR-033. This ADR supersedes the default Core data-model choice in ADR-030; ADR-030's Code Profile guidance remains valid within the Code Profile.


## ADR-033: Use one canonical Source Model before first Wiki rollout

**Status:** Accepted

**Context:** ADR-032 correctly separated the source-neutral Core from Source Adapters and Knowledge Profiles, but also introduced a V3 legacy read mode and an explicit V3-to-V4 migration path to protect hypothetical existing Wiki workspaces. The generalized `llm-wiki` workflow has not been adopted to create production Wiki workspaces. Maintaining an unused compatibility path adds branches to Init, Ingest, Query, Update, Lint, templates, and tests without protecting real user data.

**Decision:**

- Use one canonical storage generation: Source Manifest schema v4, Evidence schema v2, and Page-Source Map schema v2.
- Remove V3 legacy readers, legacy field aliases, dual-mode workflow branches, V3-to-V4 migration instructions, and compatibility-only tests.
- Treat missing, unsupported, or mismatched schema generations as INVALID. Skills stop and report the offending artifact; they do not guess, repair, convert, or fall back to another generation.
- Keep the current `schema_version` fields and values (4 / 2 / 2). They identify the canonical record formats; they do not imply support for earlier generations.
- Keep immutable Source Revision IDs and historical revision references while Evidence or accepted Wiki history depends on them. Source revision provenance is not legacy schema compatibility.
- Reconsider backward compatibility only when real adopted workspaces or external consumers exist, and make that a separate explicit decision with concrete fixtures and acceptance criteria.

**Consequences:** The executable Skills and storage contract have one path instead of a legacy/current split. No V3-to-V4 migration is provided. Before first adoption, old-format test data should be recreated under the canonical contract rather than supported through production compatibility code. This ADR supersedes only ADR-032's legacy compatibility and migration provisions; ADR-032's Core / Adapter / Profile separation and source-neutral provenance model remain authoritative.


## ADR-034: Make Source / Profile the shared workflow contract

**Status:** Accepted

**Context:** The repository has moved from a Code Wiki product to a source-neutral Engineering Wiki. The shared Core and storage records are already source-neutral, and the shared Ingest / Query / Update / Lint Skills select Knowledge Profiles by the user's objective. However, the remaining Init entry point, compatibility wrappers, operational documentation, templates, and acceptance tests still expose Code-first naming or historical assumptions. The project has not been rolled out with production Wiki workspaces, so retaining those aliases adds ambiguity without protecting adopted data.

**Decision:**
- Make Source and Knowledge Profile the two independent dimensions of the shared workflow. Source Adapters determine how a source is identified, versioned, read, and located; Profiles determine which engineering knowledge is understood and extracted.
- Use exactly five user-facing workflow Skills: `wiki-init`, `wiki-ingest`, `wiki-query`, `wiki-update`, and `wiki-lint`. Rename the Git-backed Init entry point to `wiki-init`; it initializes the currently supported Git Adapter and does not imply that non-Git Adapters exist.
- Remove the pre-generalization `code-wiki-*` compatibility entry points rather than maintaining duplicate names. New prompts, examples, and tests use only the shared `wiki-*` paths.
- Keep `code`, `spec-design`, and `architecture-synthesis` as Knowledge Profiles. Select them from the knowledge objective, not from the Source type, path, or file extension. Code-specific repository page conventions remain inside the Code Profile and must not become shared Core requirements.
- Allow one Git Source to contain implementation, requirements, design documents, tests, and configuration. Apply multiple Profiles to the same Source / Revision when the task needs those perspectives; keep their Claims and Evidence semantics distinct.
- Keep the current executable boundary explicit: Git is the only implemented Source Adapter. Independent non-Git document / media Sources remain unsupported until an Adapter is implemented and validated. This cleanup adds no Adapter, parser, file-format allowlist, service, or runtime.
- Align operational documentation, templates, fixtures, and manual acceptance matrices with this contract. Keep superseded ADRs and Changelog entries as historical records, but make their superseded status explicit.

**Consequences:** The repository exposes one consistent Source / Profile workflow without old Code Wiki aliases. A user can initialize a Git Source once, then use the shared Skills with Code, Spec / Design, or Architecture Synthesis as required. Documentation stored inside Git can participate when the host can read it and the Git Adapter can locate it; independent external documents remain outside the implemented runtime boundary.
