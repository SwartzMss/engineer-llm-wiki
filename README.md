# Engineer LLM Wiki

面向软件与系统工程的知识构建和维护框架。通过 Skills / Prompts 驱动 Coding Agent，从工程来源中提取有证据支撑的知识，并将其组织为可追溯、可审查、可持续更新的 Wiki。

项目将来源读取、领域理解和知识治理分离：

- **Source Adapter**：识别来源、绑定不可变版本、读取内容，并提供可复核的精确定位。
- **Knowledge Profile**：根据工程目标确定分析视角、关键问题和知识表达方式。
- **Wiki Core**：统一管理 Pages、Claims、Evidence、来源映射、候选变更、审核和发布。

## 架构

~~~text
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
                  Lint
       Deterministic Checks + AI Review
                    |
                    v
             Human Approval
                    |
                    v
          Explicit Publication
~~~

Source 与 Profile 是两个独立维度：同一个 Git Source 可以包含代码、需求、设计资料、测试和配置，并根据不同知识目标应用不同 Profile。Profile 由问题决定，而不是由文件扩展名决定。

## Knowledge Profiles

| Profile ID | 分析视角 | 典型问题 |
|---|---|---|
| **code** | 软件目的、模块职责、关键入口、实际实现和运行行为 | 系统如何工作？核心流程如何实现？ |
| **spec-design** | 需求、设计意图、设计理由、约束和验证意图 | 系统应该如何工作？为什么这样设计？ |
| **architecture-synthesis** | 跨来源、跨领域视角的证据比较与综合 | 设计与实现是否一致？不同资料之间有哪些关联或冲突？ |

根据用户问题选择最小的 Profile 集合。只有确实需要跨视角比较或综合时，才组合多个 Profile。

Profile 是领域理解指导，不是独立解析器、工作流引擎或单独的 Wiki。

## 工作流

~~~text
Init
  -> Ingest
  -> Lint (Deterministic Checks -> AI Review)
  -> Human Approval
  -> Explicit Publication

Query  : 默认只读，查询已发布知识，必要时核验来源
Update : 定位受影响知识，重新验证并生成候选变更
~~~

- **Init**：登记 Source 身份、不可变 Revision 和 Wiki 工作区，完成轻量初始化。
- **Ingest**：围绕用户目标理解来源主线，选择 Profile，提取 Claims / Evidence，并生成候选 Wiki 内容。跨来源综合属于有界 Ingest 任务。
- **Query**：查询已发布知识；必要时通过可用 Adapter 核验固定版本的来源，默认不修改 Wiki。
- **Update**：根据来源变化或明确的知识维护请求，重新验证受影响的 Evidence、Claims 和页面，生成候选变更。
- **Lint**：统一质量门禁，先执行确定性结构与来源检查；通过后由当前 Agent 在同一上下文执行 AI Review，并在同一份报告中记录结果。该 AI Review 是同上下文自审，不是独立验证。
- **Human Approval**：人工审核候选变更和质量报告。
- **Explicit Publication**：获得明确授权后才发布。Lint PASS 或人工批准本身都不等于发布授权。

## Skills

| Skill | 职责 |
|---|---|
| 根入口（SKILL.md） | 识别任务、选择工作流和加载所需 Profile |
| **wiki-init** | 初始化 Git Source 与目标 Wiki 工作区 |
| **wiki-ingest** | 按问题和 Profile 生成证据驱动的候选知识 |
| **wiki-query** | 查询已发布知识，必要时核验来源 |
| **wiki-update** | 增量维护知识并生成候选变更 |
| **wiki-lint** | 执行确定性检查与同上下文 AI Review |

默认从仓库根目录的 SKILL.md 进入，由根 Skill 根据任务路由。需要控制执行阶段时，也可以显式调用 skills 目录下对应的 Skill。

## 来源支持范围

当前实现 Git Source Adapter。它使用 Git commit 绑定不可变 Revision，并通过 Git 路径、行范围及 Adapter 支持的 locator 精确定位来源内容。

代码、设计文档、需求、测试和配置可以来自同一个 Git 仓库。一个来源单元只有在以下条件满足时，才能作为本次分析的有效来源：

1. 当前宿主环境能够实际读取该内容；
2. Git Adapter 能在指定 commit 上创建并重新解析精确 locator；
3. 无法读取、无法定位或存在解析限制的范围得到明确说明。

独立的非 Git 来源尚未接入可执行 Adapter。不能仅凭 Profile 指导文件的存在，就认为外部文档、文件或媒体来源已经受到支持；也不代表所有二进制、嵌入式或结构化内容都可读取。

## 快速开始

1. 准备一个 Git Source 和一个独立的 Wiki 工作区，并确认目标 commit。
2. 让 Coding Agent 读取本仓库根目录的 SKILL.md。
3. 直接描述希望理解或维护的工程问题。

例如：

~~~text
帮我理解这个仓库。先说明项目解决什么问题、主要模块分别负责什么、
关键入口在哪里，以及核心执行流程是什么。

从第一次接触这个项目的工程师视角梳理主线，不要逐文件罗列，
也不要一开始就深入非关键细节。

Git Source：<source-path>
目标 commit：<commit-sha>
Wiki 目录：<wiki-path>
~~~

如果只希望执行某个阶段，可以显式指定 Skill：

~~~text
请使用 skills/wiki-init/SKILL.md。

Git Source：<source-path>
目标 commit：<commit-sha>
Wiki 目录：<wiki-path>

本次只执行 Init，不要开始 Ingest。
~~~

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

~~~text
.
├── SKILL.md
├── skills/       # 工作流 Skills
├── profiles/     # Knowledge Profiles
├── docs/         # 架构、数据模型和治理规范
├── references/   # 报告与记录模板
└── tests/        # 验收矩阵与测试夹具
~~~

## 文档

- [总体架构](docs/architecture.md)
- [Source Model 与 Adapter 契约](docs/source-model.md)
- [Knowledge Profile 契约](docs/knowledge-profiles.md)
- [Skill 使用指南](docs/skill-usage-guide.md)
- [问题驱动抽取](docs/question-driven-extraction.md)
- [Claim / Evidence 模型](docs/claim-evidence-model.md)
- [Wiki 数据结构](docs/wiki-schema.md)
- [质量门禁](docs/quality-gate.md)
- [状态机](docs/state-machine.md)
- [Wiki 维护规范](docs/wiki-maintenance.md)

### Profile 指导

- [Code](profiles/code.md)
- [Spec / Design](profiles/spec-design.md)
- [Architecture Synthesis](profiles/architecture-synthesis.md)
