# Code LLM Wiki

一套以 **Skill / Prompt** 驱动的代码知识沉淀工作流，面向由多个独立进程/服务仓库组成的工程系统。

核心目标：从 Superproject、Git Submodules、源码和现有工程文档中提取有证据支撑的知识，以 Process 为基本单元组织，再整合成 System 级架构知识，最终沉淀到独立 Wiki 仓库。

## 当前设计范围

- **知识模型**：采用精简核心 Schema（System / Repository / Process / Claim / Evidence）；Module、Interface、Workflow、Profile、Diagram 等是按问题和证据按需创建的扩展，不是每次 Ingest 的必填清单。
- **问题驱动提取**：每个 Analysis Task 根据实际工程问题生成任务级字段 / 关系提取契约；一次性字段留在页面或 Task Report，只有具备稳定语义和重复使用价值时才提议提升为全局 Schema Extension。
- **仓库关系**：Repository 与 Process 为多对多关系；Process/Profile 映射独立记录。
- **平台范围**：QNX、Android、Linux（TBOX）。
- **平台建模**：通过 Platform Profile 区分平台共性和特有实现。
- **源码证据**：重要结论拆分为 Claim，并关联 Evidence、repository、full commit 和 locator。
- **增量更新**：通过 Page-Source Map 反向定位受源码变化影响的页面和 Claim。
- **构建关系**：可选使用 CMake Graphviz DOT 辅助分析 Target 级依赖。
- **代码分析**：Skill 源码分析是默认路径，C/C++ 也不例外。Tree-sitter 是可选的语法索引增强，仅在需要批量提取符号、include 和调用点候选时启用；不负责 C++ 语义解析，也不替代源码验证。
- **Ingest**：复用 Init Report 中按源码版本绑定的 Repository Discovery Snapshot → Manifest-driven Process Inventory → 默认每个 Process 一个基础分析任务 → Claims / Evidence → Process Wiki。Ingest 不要求用户先提问；AI 自主梳理 Process 职责、边界、实现仓库、入口和未知项。只有确有必要时才增加深度分析任务；多任务、长任务或中断恢复时才启用 Checkpoint / Session Handoff。Process 覆盖仍由 Manifest 与 LINT-015 严格检查。
- **上下文管理**：按任务边界控制源码读取和报告；短任务不强制创建 Checkpoint / Context Pack，只有多任务、长任务、中断或确需切换上下文时才启用恢复机制。
- **质量门禁**：Process Coverage Completeness（LINT-015）+ Referential Integrity → 自动委派独立 Review Subagent → 风险分级的批量 Human Review → 显式授权发布；人工只处理关键决策，不逐条确认代码实体。
- **状态管理**：Claim、Evidence、Change Set、Review、Human Decision 和 Publication 状态分开管理。
- **输出语言**：Skill 指令以英文维护；Wiki 和报告默认简体中文。
- **知识维护**：目标 Wiki 自带 `AGENTS.md` 维护入口、持续同步的 `index.md` 和追加式 `log.md`；普通查询默认只读，用户要求保存的问答成果进入候选更新与评审。

## 使用阶段与工作流

首次构建知识库时，按以下路径执行：

```text
Init（一次性初始化 / 仓库盘点）
  -> Ingest（真正的源码分析与 Process Wiki 生成）
  -> Integrate（按需：跨 Process 的 System 级整合）
  -> Process Coverage + Lint
  -> Independent Review
  -> Human Approval
  -> Explicit Publication
```

**Init 和 Ingest 是基本首次使用流程。** Init 只建立可信的来源清单、Process 候选清单和 Wiki 骨架，不做深度源码蒸馏；Ingest 才是第一次真正分析工程源码、生成 Claim / Evidence 和 Process 页面。

Integrate 不是每次必经步骤：只有需要把多个 Process 的知识整合成 System 架构、跨进程接口和工作流时才执行。单个 Process 的分析可以在 Ingest 后进入质量门禁。

发布后进入日常维护：

- `query`：先检索已发布知识；不足时可在可用的 pinned source 上做有边界的只读源码调查，默认不写 Wiki。
- `update`：源码变化或用户要求保存新发现时，按影响范围增量更新，并经过适用的质量门禁。

各操作职责：

- `init`：一次性盘点 Superproject、Submodules、AGENTS.md、commit、Repository / Process / Profile 候选映射，并在 Initialization Report 中记录可复用的 Repository Discovery Snapshot。
- `ingest`：消费 Init Snapshot，按 Process 生成最小基础知识；AI 自主提出基础分析问题并通过有边界的任务读取源码，按需调用 Code Analysis，生成 Claim-Evidence 对应的 Process 页面。
- `integrate`：按需整合多个 Process，形成 System 级架构、进程关系、接口和跨进程工作流。
- `query`：查询已发布知识，明确区分事实、推断、未知和过期内容；需要保存答案时转入 `update`。
- `update`：根据源码变化和 Page-Source Map，或明确要求保存的查询发现，生成候选增量更新。
- `review`：质量门禁中的独立 Review，由入口 Skill 自动委派隔离的 Subagent。
- `code-analysis`：Ingest 内按需调用的 Repository 内部代码分析子流程；默认使用定向源码检查，Tree-sitter 仅在确有收益时启用。
- `lint`：质量门禁，检查结构、链接、证据、映射、状态和一致性。

## 仓库结构

- `SKILL.md`：入口 Skill 与工作流路由。
- `skills/`：8 个独立工作流 Skill（含按需执行的 Code Analysis）。
- `docs/`：架构、Schema、Claim/Evidence、状态机、失败处理、质量门禁、人工审批和 Skill 合约。
- `references/`：知识模板、Manifest、Page-Source Map、各类报告和决策记录模板。
- `examples/`：合成示例材料。
- `scripts/code_analysis/tree_sitter_extract.py`：可选 Tree-sitter C/C++ 语法提取器，由 Code Analysis Skill 在需要时调用；不编译目标工程。
- `scripts/code_analysis/requirements-tree-sitter.txt`：可选 Tree-sitter 语法索引的固定版本依赖清单。
- `scripts/code_analysis/wheelhouse/`：由 CI 从 PyPI 固定版本构建并校验 SHA256 的离线 Wheelhouse，随仓库分发。
- `scripts/code_analysis/install_tree_sitter.py`：校验平台、版本和 SHA256，并通过 `--no-index` 从仓库内安装；默认绝不联网。
- `scripts/code_analysis/assemble_tree_sitter_wheelhouse.py`：CI 专用 Wheelhouse 组装器，验证 PyPI 发布的 SHA256。
- `tests/test_tree_sitter_wheelhouse.py`：离线安装、平台识别、Wheelhouse 完整性与篡改检测测试。
- `tests/test_tree_sitter_extract.py`：Tree-sitter 提取器的解析、产物和失败安全测试。
- `tests/recovery_fixture.py`：生成和检查恢复演练的数据，不执行 Wiki 工作流；见 [合成恢复验证](examples/recovery-validation.md)。

## 可选 Tree-sitter 离线安装

普通 Ingest 和 C/C++ 源码分析不要求安装 Tree-sitter。只有在需要结构化提取大量 C/C++ 符号、include 或调用点候选时，才考虑启用它。

如需启用，在 Code LLM Wiki 仓库根目录执行：

```bash
python scripts/code_analysis/install_tree_sitter.py
```

安装器校验仓库内 Wheelhouse 的 SHA256，并使用 `--no-index --find-links` 离线安装，不访问 PyPI。安装仍需用户明确授权。当前 Wheelhouse 覆盖 Linux / Windows x86_64、CPython 3.10 / 3.12；其它平台或 Python 版本暂不支持。

Tree-sitter 未安装、版本不兼容或初始化失败时，继续使用 Skill 定向源码分析；只有明确依赖解析器产物的局部任务才报告相应能力缺口，不阻塞普通 Ingest。

## 核心约束

- 不按目录结构机械划分 Process。
- Repository ↔ Process 为多对多；Profile 支持必须落到 Process 级别。
- 区分 Build Dependency、Runtime Dependency、IPC 和 Startup Ordering。
- CMake DOT 只能作为构建关系证据，不能据此推断运行时关系。
- 平台共性必须有证据支撑；未知内容标记为 Unknown。
- 重要 Claim 必须有逐条 Claim-Evidence 映射。
- 未通过 Lint、独立 Review、人工批准并显式发布的候选内容不得作为正式知识。
- 人工审核按 Change Set 批量决策；不要求逐个确认 Component、Function 或 Relation，关键歧义集中升级。
- 非阻塞 Unknown 必须如实保留，不因未知而自动要求人工补答案，也不得伪装为 Verified。
- 人工审批绑定精确 Diff、Wiki revision 和相关 Source Manifest/source revisions；内容变化使审批失效。
- 增量更新不得覆盖未经确认的人工修订。
- 失败、跳过、不可访问和未执行的检查必须显式报告，不能伪装成 PASS。

## 使用入口与生成物

保留本仓库的完整目录，让具备文件、Git 和隔离子 Agent 能力的 Coding Agent 读取根目录 `SKILL.md`，并提供源码工作区、独立 Wiki Git 仓库和首轮分析范围。工作流引用路径以本 Skill 仓库根目录为基准。当前没有独立 CLI 或后台服务。

`init` 在目标 Wiki 仓库生成维护入口和骨架：

```text
AGENTS.md                    # 本地维护规则、路径和完整 Skill 的版本化定位信息
wiki/
  index.md                   # 页面链接、摘要、范围及发布状态
  log.md                     # 已发生操作的追加式时间线
  system/ processes/         # 系统与进程知识
  interfaces/ workflows/     # 接口与跨进程流程
  _meta/                     # 源码清单、结论/证据、变更与评审记录
```

后续 Agent 从目标仓库的 `AGENTS.md` 开始，查询先读索引。用户要求“把这个分析保存到 Wiki”时，先复用已有页面与原始证据，再生成候选变更并通过原有检查、评审和发布流程。源码版本不变也可能产生新的知识变更。

普通查询默认不写文件，也不写日志；可在目标 Wiki 明确启用仅记录查询日志的策略。检查与评审后产生的事件由主 Agent 记录在冻结快照之外，不得修改已经评审的候选内容。详情见 [Wiki 维护规则](docs/wiki-maintenance.md)。

这套结构采用 [Karpathy 的 LLM Wiki 思路](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)，并针对代码工程增加证据、版本和评审约束。原文是可按领域调整的模式说明，不是固定目录标准；本项目不宣称通过官方符合性认证。

## 设计规范索引

- [Architecture](docs/architecture.md)
- [Context-Bounded Ingestion and Session Handoff](docs/context-management.md)
- [Wiki Schema](docs/wiki-schema.md)
- [Question-Driven Knowledge Extraction](docs/question-driven-extraction.md)
- [Wiki Navigation, Logging, and Query Capture](docs/wiki-maintenance.md)
- [Snapshot Binding and Cross-session Recovery](docs/snapshot-binding.md)
- [Publication Progress and Safe Retry](docs/publication-recovery.md)
- [Repository-Scoped Code Analysis Model](docs/code-analysis-model.md)
- [Code Analysis Provider Contract](docs/code-analysis-provider.md)
- [Claim / Evidence / Page-Source Map](docs/claim-evidence-model.md)
- [Workflow State Model](docs/state-machine.md)
- [Failure Handling](docs/failure-handling.md)
- [Skill Contracts](docs/skill-contracts.md)
- [Source Evidence](docs/source-evidence.md)
- [Strict Quality Gate](docs/quality-gate.md)
- [Automatic Independent Review Execution](docs/independent-review-execution.md)
- [Human Review and Publication](docs/human-review.md)
- [Risk-Based Human Escalation and Batch Review](docs/human-escalation-policy.md)
- [Process Inventory and Wiki Coverage Completeness](docs/process-coverage.md)
- [Language Policy](docs/language-policy.md)
- [Architecture Decisions](docs/decisions.md)

## Report and template index

- Claim / Evidence: `references/claim-template.md`
- Analysis Plan: `references/analysis-plan-template.md`
- Analysis Task: `references/analysis-task-template.md`
- Process Coverage Report: `references/process-coverage-report-template.md`
- Process Omission Decision: `references/process-omission-decision-template.md`
- Ingestion Checkpoint: `references/checkpoint-template.md`
- Session Handoff: `references/session-handoff-template.md`
- Session Context Pack: `references/context-pack-template.md`
- Change Set: `references/change-set-template.md`
- Platform Profile: `references/platform-profile-template.md`
- Architecture Decision: `references/architecture-decision-template.md`
- Source Manifest: `references/source-manifest-template.md`
- Page-Source Map: `references/page-source-map-template.md`
- Repository / Process / System / Interface / Workflow / Platform Profile: `references/*-template.md`
- Init / Ingestion / Integration / Update / Lint / Review: `references/*-report-template.md`
- Automatic Review Subagent Task: `references/review-agent-task-template.md`
- Human Review Summary: `references/human-review-summary-template.md`
- Human Decision: `references/human-decision-template.md`
- Code Analysis Snapshot / Report: `references/code-analysis-snapshot-template.md`, `references/code-analysis-report-template.md`
- Example Code Analysis Snapshot: `examples/code-analysis-snapshot.yaml`
- Repository Module page: `references/module-template.md`
- Destination Wiki Entry: `references/wiki-agents-template.md`
- Content Index / Operation Log: `references/wiki-index-template.md`, `references/wiki-log-template.md`
- Query Capture: `references/query-capture-template.md`
- Snapshot Binding: `references/snapshot-binding-template.md`
- Publication Plan / Progress and Authorization: `references/publication-plan-template.md`, `references/publication-progress-template.md`

The current design defines a context-bounded, resumable Skill workflow. Bounded Skill source inspection is the default for all supported source languages, including C/C++; Tree-sitter is an optional syntax-index enhancement. Clang AST and compiler-backed semantic analysis remain deferred. This repository does not yet claim a real business repository has passed an end-to-end Code Analysis POC.
