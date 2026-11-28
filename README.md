# Engineer LLM Wiki

面向软件与系统工程的知识构建和维护框架。通过 Skills / Prompts 驱动 Coding Agent，从受支持的工程来源中提取有证据支撑的知识，并将其组织为可追溯、可审查、可增量更新的 Wiki。

项目采用统一的知识生命周期，同时将**来源读取**与**领域理解**分离：

- Source Adapter 负责识别来源、解析不可变版本、读取内容并提供可复核的精确定位。
- Knowledge Profile 负责根据工程问题确定分析视角、关键问题和知识表达方式。
- Wiki Core 负责 Claims、Evidence、页面映射、变更、审核和发布治理。

## 架构

```text
Git Source
    |
    v
Git Source Adapter
(identity / revision / read / locator)
    |
    +------------------------------+
                                   |
Question / Engineering Task       |
    |                              |
    v                              |
Knowledge Profile                  |
(code / spec-design /              |
 architecture-synthesis)           |
    |                              |
    v                              v
             Wiki Core
  Pages / Claims / Evidence / Source Map
  Change Sets / Review / Publication
             |
      +------+------+
      |             |
    Query         Update
   read-only     candidate
                    |
                    v
             Lint / AI Review
                    |
                    v
             Human Approval
                    |
                    v
          Explicit Publication
```

Source 与 Profile 是两个独立维度：同一个 Git Source 可以同时包含实现代码、需求、设计资料、测试和配置；同一个 Source 可以按不同知识目标应用多个 Profile。文件类型或扩展名本身不会决定 Profile。

## Knowledge Profiles

| Profile ID | 分析视角 | 典型问题 |
|---|---|---|
| `code` | 软件目的、模块边界、关键入口、实际实现和运行行为 | 系统如何工作？关键流程如何实现？ |
| `spec-design` | 需求、设计意图、设计理由、约束和验证意图 | 系统应该如何工作？为什么这样设计？ |
| `architecture-synthesis` | 跨来源、跨领域视角的证据比较与综合 | 设计与实现是否一致？不同资料之间有哪些关联或冲突？ |

按用户的问题选择最小的 Profile 集合。只有当问题确实需要跨视角比较时，才组合多个 Profile。

Profile 是可复用的领域指导，不是独立解析器、工作流引擎或单独的 Wiki。

## 工作流

```text
Init
  -> Ingest
  -> Lint (Deterministic Checks -> AI Review)
  -> Human Approval
  -> Explicit Publication

Query  : 默认只读，基于已发布知识回答问题
Update : 识别来源变化，更新受影响知识并进入质量门禁
```

- **Init**：登记 Source 身份、不可变 Revision、访问状态和轻量导航信息；不创建领域知识。
- **Ingest**：围绕用户目标理解来源主线，选择 Profile，提取 Claims / Evidence，并生成候选 Wiki 内容。跨来源综合属于有界 Ingest 任务。
- **Query**：查询已发布知识；必要时通过可用 Adapter 对固定版本来源进行有限核验，默认不修改 Wiki。
- **Update**：根据来源变化或明确的知识维护请求，重新验证受影响的 Evidence、Claims 和页面，生成候选变更。
- **Lint**：单一质量门禁。先执行确定性结构与来源检查；通过后由当前 Agent 在同一上下文执行 AI Review，并在一份 Lint Report 中记录结果。该 AI Review 是同上下文自审，不是独立验证。
- **Human Approval**：人工审核精确候选变更及质量报告。
- **Explicit Publication**：只有获得明确发布授权后才发布。Lint PASS 或人工批准本身都不等于发布授权。

## Skills

| Skill | 职责 |
|---|---|
| `wiki-init` | 初始化 Git Source 与目标 Wiki 工作区 |
| `wiki-ingest` | 按问题和 Profile 生成证据驱动的候选知识 |
| `wiki-query` | 查询已发布知识，必要时核验来源 |
| `wiki-update` | 增量维护知识并生成候选变更 |
| `wiki-lint` | 执行确定性检查与同上下文 AI Review |

默认从仓库根目录的 `SKILL.md` 进入，由根 Skill 根据任务选择工作流和需要加载的 Profile。需要控制执行阶段时，也可以显式调用对应的 `skills/wiki-*/SKILL.md`。

## 当前支持范围

### Source Adapter

当前实现 Git Source Adapter。它使用 Git commit 绑定不可变 Revision，并通过 Git 路径、行范围及 Adapter 支持的其他 locator 精确定位来源内容。

代码、设计文档、需求、测试和配置可以存放在同一个 Git 仓库中。一个来源单元只有在以下条件同时满足时，才可作为本次分析的有效来源：

1. 当前宿主环境能够实际读取该内容；
2. Git Adapter 能在指定 commit 上创建并重新解析精确 locator；
3. 读取范围、解析限制和无法访问的内容得到明确披露。

独立的非 Git 来源尚无可执行 Adapter。未接入的外部文档、文件、媒体或其他来源，不能仅凭 Profile 指导文件的存在就视为已支持。

### Wiki 数据契约

所有 Wiki 工作区使用统一的来源中立数据模型：

- Source Manifest：v4
- Evidence：v2
- Page-Source Map：v2

Core 保存 Source ID、Revision ID 和 Adapter-defined Locator；具体 locator 的解释与解析由对应 Adapter 负责。数据版本不符合当前契约时，工作流会停止并报告无效，不会猜测或自动转换。

### 执行方式

- 以 Skills / Prompts 驱动 Coding Agent。
- Agent 需要能够读取本仓库的 Skill 与 Profile 文件、访问 Git Source、读写指定 Wiki 工作区，并执行所需的 Git 操作。
- 不要求部署自有服务端 API、MCP Server、RAG 服务或向量数据库。

## 快速开始

### 1. 准备工作区

准备一个 Git Source 和一个用于保存知识的独立 Wiki 工作区，并确认要分析的 Git commit。代码与设计资料可以来自同一个 Git 仓库。

### 2. 加载入口 Skill

让 Coding Agent 读取本仓库根目录的 `SKILL.md`，并遵循其中的任务路由、Profile 选择和质量约束。

### 3. 描述知识目标

例如：

```text
帮我理解这个仓库。先说明项目目的、主要模块、关键入口和核心执行流程。
从第一次接触这个项目的工程师视角梳理主线，不要逐文件罗列，也不要一开始就深入非关键细节。

Git Source：<source-path>
目标 commit：<commit-sha>
Wiki 目录：<wiki-path>
```

如果只希望执行某个阶段，可以显式指定 Skill，例如：

```text
请使用 skills/wiki-init/SKILL.md。

Git Source：<source-path>
目标 commit：<commit-sha>
Wiki 目录：<wiki-path>

本次只执行 Init，不要开始 Ingest。
```

## 设计原则

- **问题驱动**：从工程目标和关键问题出发，不机械穷举文件、实体或字段。
- **先主线，后细节**：先理解系统目的、主要模块、入口和核心流程，再按问题需要深入。
- **证据优先**：重要 Claims 必须关联到不可变来源版本和可复核 locator。
- **语义与来源解耦**：Adapter 负责读取和定位，Profile 负责领域理解，Wiki Core 负责知识治理。
- **轻量模型**：按实际问题提取必要知识，不预设庞大的通用 Schema。
- **保留不同视角**：设计意图、实际实现和测试结果分别记录；冲突不被静默合并。
- **渐进维护**：根据来源变化定位受影响知识，重新验证后再更新。
- **保护人工决策**：保留人工修改；审核、批准和发布是不同的治理边界。
- **明确未知与限制**：不把未读取、无法定位或证据不足的内容写成已验证事实。
- **中文交付**：除非用户另有要求，Wiki 页面、报告和面向用户的回答默认使用简体中文；Skill 指令和可复用 Prompt 使用英文。

## 项目结构

```text
.
├── SKILL.md                 # 根入口与公共约束
├── skills/                  # 五个工作流 Skills
├── profiles/                # Knowledge Profile 指导
├── docs/                    # 架构、数据契约和治理规范
├── references/              # 报告与记录模板
└── tests/                   # 验收矩阵与测试夹具
```

## 文档

- [总体架构](docs/architecture.md)
- [Source Model 与 Adapter 契约](docs/source-model.md)
- [Knowledge Profile 契约](docs/knowledge-profiles.md)
- [Skill 使用指南](docs/skill-usage-guide.md)
- [问题驱动抽取](docs/question-driven-extraction.md)
- [Claim / Evidence 模型](docs/claim-evidence-model.md)
- [质量门禁](docs/quality-gate.md)
- [状态机](docs/state-machine.md)
- [Wiki 维护规范](docs/wiki-maintenance.md)

### Profile 指导

- [Code](profiles/code.md)
- [Spec / Design](profiles/spec-design.md)
- [Architecture Synthesis](profiles/architecture-synthesis.md)

项目参考了 [Karpathy 的 LLM Wiki 思路](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)，并将问题驱动的知识整理与工程来源追溯、质量审核和增量维护结合。
