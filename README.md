# Engineering LLM Wiki

一套以 **Skill / Prompt** 驱动的工程知识构建与维护框架。它帮助 AI 从代码仓库、工程设计文档及其他工程资料中提取有证据支撑的知识，并将其沉淀为可追溯、可审查、可持续更新的 Wiki。

项目的目标不是把所有来源压进同一种领域模型，而是统一知识生产流程和证据治理方式，同时允许不同来源类型、不同工程知识领域保留各自需要的结构。

> **当前实现状态：** Wiki 工作区统一采用 Source Manifest v4、Evidence v2 和 Page-Source Map v2；不提供旧版 Schema 兼容或自动迁移。当前 Source Adapter 仅实现 Git。通用 `wiki-ingest` / `wiki-lint` 已支持 Code、Spec / Design、Architecture Synthesis 三种 Profile，但仅限宿主能够读取且 Git Adapter 能精确定位的 Git-backed 来源单元；外部非 Git 来源仍未接入。Query / Update 暂时仍是 Code-specific。

## 架构概览

核心采用三个相互独立的部分：

1. **Wiki Core**：负责统一的知识生命周期、Claim / Evidence、来源追溯、变更管理、质量门禁和发布治理。
2. **Source Adapters**：负责识别和读取不同来源、绑定不可变版本、提取结构并提供精确来源定位。Adapter 不负责判断应该提取哪类领域知识。
3. **Knowledge Profiles**：负责定义某类工程问题应该关注什么、如何解释知识以及何时需要领域概念。Profile 不负责解析文件格式，也不绑定某个解析器。

```text
Code Repository ──> Git Adapter ─────────────┐
Files / Documents / Media ─> Source Adapters ─┤
Connected / Structured Sources ─> Adapters ──┤
                                        v
Question / Task ──> Knowledge Profile -> Ingest
                                        |
                                        v
                                    Wiki Core
                       Pages / Claims / Evidence / Source Map
                                        |
                                        v
                         Lint -> Human Approval -> Publish

                  Query (read-only) / Update (incremental)
```

来源类型和知识领域是两个独立维度：同一个文档可以支持多个知识 Profile；同一个 Profile 也可以使用代码、文档和图表等多种来源。详细边界见：

- [总体架构](docs/architecture.md)
- [Source Model 与 Adapter 契约](docs/source-model.md)
- [Knowledge Profile 契约](docs/knowledge-profiles.md)
- [Code Profile](profiles/code.md) · [Spec / Design Profile](profiles/spec-design.md) · [Architecture Synthesis Profile](profiles/architecture-synthesis.md)

## 核心原则

- **Source-neutral Core**：Core 不绑定 Git、任何特定文件格式或某一种解析工具；来源身份、版本和定位由 Adapter 提供。
- **问题驱动**：从用户问题、工程目标和来源中发现关键问题。先建立整体理解，再按需深入，不机械穷举文件、实体或字段。
- **轻量知识模型**：共享 Page、Claim、Evidence、Source Manifest、Page-Source Map 和 Change Set。领域实体与字段按任务需要创建，不预设庞大的 Universal Schema。
- **证据优先**：重要结论必须关联到精确来源版本和可复核的 locator；明确区分事实、推断、未知、过期和冲突。
- **渐进式深入**：先回答“这个系统 / 模块 / 文档集在讲什么、主线是什么”，只有问题需要时才深入函数、调用关系、接口细节、图表语义或约束。
- **来源与语义解耦**：Adapter 解决“如何读取和定位来源”；Profile 解决“应该理解和提取什么”。两者不做一对一绑定。
- **增量维护**：通过 Source Manifest、Evidence 和 Page-Source Map 定位来源变化影响的 Claims 与 Wiki 页面。
- **严格质量门禁**：候选知识经过统一 Lint（确定性检查 + AI Review）、人工批准和显式发布后，才能成为正式知识。
- **Skill-first**：工作流由 Skills / Prompts 驱动；不要求自建服务、MCP Server、RAG 或向量数据库。

## 统一工作流

```text
Init
  -> Ingest
  -> Lint (Deterministic Checks -> AI Review)
  -> Human Approval
  -> Explicit Publication

Query  : 默认只读，结合已发布 Wiki 与必要的来源核验
Update : 识别来源变化，更新受影响知识并进入相同质量门禁
```

- **Init**：登记来源身份、不可变版本和 Wiki 工作区，执行轻量初始化。
- **Ingest**：读取 Adapter 提供的来源快照，按问题和 Profile 理解主线、提取 Claims / Evidence 并生成候选知识。跨来源整合属于 Ingest 中的有界任务，不设置独立的 Integrate 阶段。
- **Lint**：统一入口，先执行确定性结构与来源检查；通过后由当前 Agent 在同一上下文执行 AI Review，并在同一份 Lint Report 中记录两个阶段的结果。
- **Human Approval**：人工检查候选差异和审核结果，决定是否批准。
- **Explicit Publication**：只有获得明确授权后才发布。AI Review PASS 不等于人工批准，人工批准也不等于发布授权。
- **Query / Update**：分别负责只读查询和增量知识维护。

## 当前能力与目标能力

| 范围 | 当前状态 | 说明 |
|---|---|---|
| Git Source Adapter | <strong>已实现</strong> | 当前唯一可执行 Adapter；Init / Ingest / Query / Update / Lint 仍依赖 Git 来源 |
| Source-neutral Core records | <strong>已实现</strong> | 统一使用 Manifest v4 / Evidence v2 / Page-Source Map v2；不支持旧版 Schema 兼容 |
| Code Knowledge Profile | <strong>已实现</strong> | 通用 Ingest / Lint，以及现有 Code Query / Update |
| Spec / Design Profile | <strong>Ingest / Lint 已实现</strong> | 可分析 Git 来源中宿主可读取、Adapter 可定位的规范与设计资料；不承诺所有二进制格式 |
| Architecture Synthesis Profile | <strong>Ingest / Lint 已实现</strong> | 可在同一次 Ingest 中进行有界跨 Source / Profile 综合，限当前可执行来源 |
| Non-Git Source Adapters | 设计阶段 | 尚未接入其他来源的运行时读取、版本解析和定位能力 |
| Query / Update 的 Profile 泛化 | 待处理 | 当前仍只支持 Code Profile 工作流 |

Wiki Core 统一使用 Source ID、Revision ID 和 Adapter-defined Locator；Git Adapter 使用 Git commit 与路径作为自身的版本和定位语义。当前只接受 Manifest v4 / Evidence v2 / Page-Source Map v2，不提供旧版读取或迁移。

## 当前使用方式

1. 准备源码仓库和独立 Wiki 工作区，确认源码 commit。
2. 让 Coding Agent 读取本项目根目录的 `SKILL.md`。
3. 直接用自然语言描述任务；根 Skill 会根据目标选择当前已实现的 Skill。

例如：

```text
帮我理解这个仓库。先说明项目目的、主要模块、关键入口和核心执行流程。
先建立整体认识，不要逐文件罗列，也不要一开始就深入非关键细节。
```

需要精确控制阶段时，可以显式指定对应的 Skill：

```text
请使用 skills/code-wiki-init/SKILL.md。
Git Source：<source-path>
Wiki 目录：<wiki-path>
本次只执行 Init，不要开始 Ingest。
```

### 当前 Skill 导航

| Skill | 用途 |
|---|---|
| 根入口 `SKILL.md` | 任务识别、自动路由和公共约束 |
| `code-wiki-init` | 初始化当前支持的 Git Source 和 Wiki 工作区 |
| `wiki-ingest` | 按用户目标选择 Source / Profile，生成证据驱动的知识 |
| `code-wiki-query` | 查询 Code Profile 知识，默认只读 |
| `code-wiki-update` | 更新 Code Profile 知识或按请求保存查询结果 |
| `wiki-lint` | 对声明的 Source / Profile 范围执行确定性检查 + 同上下文 AI Review |
| `code-wiki-ingest` / `code-wiki-lint` | 兼容旧路径，分别委托给通用 Ingest / Lint |

Init、Query、Update 暂时保留历史 `code-wiki-*` 名称；Ingest 和 Lint 已提供通用入口。旧的 `code-wiki-ingest` / `code-wiki-lint` 路径保留为兼容入口。

完整的调用方式、可复制示例、Source / Profile 选择、分析范围控制和常见问题见 [Skill 使用指南](docs/skill-usage-guide.md)。

## 质量与安全

- 只把来源证据能够支持的内容写成事实；来源类型不同，不降低证据要求。
- 不把文件名、目录名、标题、构建依赖或图表视觉相邻关系单独当作行为证据。
- 设计意图与实际实现是不同来源、不同语义的 Claims；发生冲突时记录差异，不自动判定哪一方正确。
- 不因知识结构需要而臆造实体、架构层级、关系或字段。
- 保留未知项、证据冲突、解析警告和分析范围限制。
- 不覆盖人工修改；遇到无法安全合并的冲突先停止并报告。
- 不通过统一 Lint（包含 AI Review）、人工批准和显式授权，不发布候选知识。
- 原始来源及其二进制资产不默认复制到 Wiki 仓库；遵守来源权限、保密和存储策略。

## 后续路线

以下是能力建设顺序，不代表相关能力已经实现或完成验证：

1. **验证当前 Git 工作流**：选择一个真实代码仓库，形成可复现的 Init、Ingest、Wiki-only Query、源码辅助 Query、Lint / AI Review、人工批准和显式发布验证记录。仓库内受 Git 管理的工程文档可以作为同一 Git Source 的内容；这不等于已经支持独立的外部文档来源。
2. **验证增量维护**：基于同一 Wiki 验证源码 Revision 变化、Evidence / Claim / Page 影响映射、Stale 与重新验证、人工编辑保护、审批失效和发布恢复。
3. **接入外部文档来源**：出现明确的真实使用场景后，再实现格式无关的 Document Source Adapter，并根据实际文档类型决定扩展 Spec / Design Profile 或增加更通用的 Engineering Document Profile。不预设文件格式白名单或固定解析器。
4. **验证代码与设计资料联合理解**：先用当前 Git Adapter 对同一仓库中的代码和设计资料执行跨 Profile Ingest；设计意图与代码实际行为必须保持为不同的证据视角。独立外部文档来源仍需等待非 Git Adapter。

本项目保持单一 Wiki 仓库和统一 Core，不再把迁移或归档独立 Spec 仓库作为路线阶段。

本项目参考 [Karpathy 的 LLM Wiki 思路](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)，并将其与工程来源追溯、版本管理、质量门禁和增量维护结合。
