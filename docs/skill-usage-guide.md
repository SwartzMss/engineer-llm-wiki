# Skill 使用指南

本文介绍如何在 Coding Agent / IDE 中使用 Engineering LLM Wiki。根目录 `SKILL.md` 是统一入口，子 Skill 负责具体工作流。日常任务可以直接用自然语言提出；需要控制阶段、范围或执行方式时，再显式指定 Skill。

## 1. 使用前准备

- **源码仓库**：待分析的 Git 仓库。尽量使用干净工作区，并确认目标 commit。
- **Wiki 工作区**：用于保存知识的独立目录或 Git 仓库。源码和 Wiki 应是两个明确的工作区。
- **Coding Agent**：能够读取 Skill 文件，并具备访问源码、读写指定 Wiki 目录和执行必要 Git 操作的权限。

首次使用时，先让 Agent 读取本项目根目录的 `SKILL.md`。如果 Agent 不会自动发现 Skill，可以直接告诉它：

```text
请先读取当前项目根目录的 SKILL.md，并按照其中的任务路由和安全边界执行。
```

不要把 Wiki 输出写回源码仓库，除非你明确选择这种布局。

## 2. Skill 清单

| Skill | 职责 | 什么时候使用 |
|---|---|---|
| `llm-wiki`（根入口） | 识别任务、路由到具体 Skill、执行公共约束 | 默认入口；不确定选哪个 Skill 时 |
| `code-wiki-init` | 初始化当前支持的 Git Source、版本和 Wiki 工作区 | 首次接入 Git 来源，或重新核对源码基线 |
| `wiki-ingest` | 按知识目标选择 Source / Profile，生成证据驱动的 Wiki | 首次建立知识、理解代码、分析设计资料或跨来源问题 |
| `wiki-query` | 按问题选择 Profile，检索已发布知识并在必要时检查固定版本 Source | 日常工程问答；默认只读 |
| `wiki-update` | 按受影响知识的 Profile 更新内容，或保存明确授权的查询结果 | Source 变化、知识修正、查询结果沉淀 |
| `wiki-lint` | 对声明的 Source / Profile 范围执行确定性检查和同上下文 AI Review | 所有候选知识变更的默认质量门禁 |
| `code-wiki-ingest` / `code-wiki-query` / `code-wiki-update` / `code-wiki-lint` | 兼容旧调用路径，委托给通用工作流 | 兼容已有 Prompt / 工作流 |

根入口负责选择和协调流程。通常不需要用户逐个拼接子 Skill；显式调用子 Skill 主要用于阶段控制、专项执行和调试。

## 3. 三种调用方式

### 3.1 自然语言自动路由（推荐日常使用）

只描述目标和必要约束，由根 `SKILL.md` 选择对应 Skill。

```text
帮我理解这个仓库。先说明它解决什么问题、主要模块、
关键入口和核心执行流程。先建立整体认识，不要逐文件罗列。
```

### 3.2 显式指定 Skill

当你希望限定执行阶段，或不希望 Agent 自行扩大任务时，直接给出 Skill 路径。

```text
请使用 skills/code-wiki-init/SKILL.md。

Git Source 目录：<source-path>
Wiki 目录：<wiki-path>

本次只执行 Init。确认仓库身份、当前 commit、Submodule 状态和
Wiki 工作区；不要开始 Ingest，不要提交或发布。
```

```text
请使用 skills/wiki-ingest/SKILL.md。

Source IDs：<source-id-or-ids>
Profile：code

基于当前 Source Manifest 执行 Ingest。
先解释软件的目的、主要职责、关键入口和核心执行路径；只在理解主线确实需要时深入函数和调用关系。
```

显式指定 Skill 不会绕过该 Skill 的前置条件、证据要求、质量门禁或权限边界。

### 3.3 组合多个 Skill / 执行完整流程

当目标是完成一次端到端知识生产，可以描述完整目标，让根入口按工作流调用所需 Skill：

```text
对 <source-id> 完成一次 Code Profile 知识构建：

1. 检查现有 Init 结果、Source Manifest 和源码 commit。
2. 如果初始化信息缺失或过期，先完成必要的 Init。
3. 执行 Ingest，生成有源码证据的候选 Wiki。
4. 调用一次 Lint；其内部先执行确定性检查，通过后自动执行同一 Agent 上下文中的 AI Review。
5. 汇总 Wiki Diff、统一 Lint Report（包含两个阶段结果）和未解决问题。

不要替我进行 Human Approval，不要 push、merge 或发布。
```

不要要求每个任务都从 Init 重新开始。已有 Manifest 和发现快照仍与当前源码身份、commit、工作区状态匹配时，应复用它们；过期或不匹配时才重新初始化相关范围。

## 4. 按任务选择 Skill

### 首次初始化

```text
初始化 Engineering Wiki。
Source: <source-path>
Wiki: <wiki-path>

检查源码仓库、commit、Submodule 和适用的 AGENTS.md，
创建必要的 Wiki 工作区文件，并输出 Init Report。
本次只做 Init。
```

Init 是轻量准备，不负责解释完整架构，也不应批量生成模块页面。

### 首次理解仓库（Code Profile）

```text
对当前 Git Source 执行 Ingest，使用 code Profile。

我第一次接触这个项目。请先回答：
- 这个项目是做什么的，主要解决什么问题？
- 整体由哪些主要部分组成，各自负责什么？
- 从哪里启动，核心执行路径是什么？
- 主要依赖、接口和外部交互是什么？
- 哪些关键结论还缺少证据？

把有长期价值的结论沉淀到 Wiki，并为重要事实保留源码证据。
```

不需要先设计一套完整问题清单。Ingest 应从仓库主线和用户目标出发，逐步形成必要的问题。

### 理解设计资料（Spec / Design Profile）

```text
请使用 skills/wiki-ingest/SKILL.md。

Source IDs：<source-id-or-ids>
Profile：spec-design

从第一次接触这些资料的读者视角，先说明它们描述的系统、要解决的问题、核心方案、主要职责边界、关键接口和工作流程。
区分强制要求、建议、设计意图、假设和验证要求；不要把文档中的要求当成已经实现或验证的事实。
只在理解主线需要时展开细节，并为重要结论保留精确来源证据。
```

该示例要求 Source Adapter 能读取所选资料并提供可复核 locator。当前只支持 Git Adapter；外部非 Git 来源或宿主无法读取的文件格式会被报告为不可用，不会自动转换或猜测。

### 理解指定模块

```text
深入理解 <module-or-directory>，并结合它的上下游模块。

重点说明职责边界、入口、主流程、关键接口、依赖和协作方式。
先讲清楚模块在整个项目中的位置；只有影响理解时才展开函数级细节。
将有长期复用价值且有证据支持的内容更新到 Wiki。
```

### 日常工程问答（Profile 自动选择）

```text
请使用 skills/wiki-query/SKILL.md。

问题：<engineering-question>

根据问题选择最小的 Profile 集。优先检索已发布 Wiki；
证据不足或我要求核验时，再通过对应 Adapter 检查固定版本 Source。
区分设计意图、实际实现、测试结果、推断、未知和冲突。
保持只读，不修改 Wiki。
```

例如：
- “这个模块实际怎么工作？”通常选择 `code`。
- “设计要求系统具备什么能力？”通常选择 `spec-design`。
- “实现是否符合设计要求？”选择相关领域 Profile，并在确有跨视角比较时加入 `architecture-synthesis`。

### Source 变化后更新

```text
请使用 skills/wiki-update/SKILL.md。

比较 Source 从 <old-revision> 到 <new-revision> 的变化。
根据 Page-Source Map 定位受影响的 Evidence、Claims 和 Wiki 页面，
恢复这些知识原有的 Profile 视角，重新验证相关结论，
保护人工修改，并生成候选 Diff 和 Update Report。
先不要批准或发布。
```

### 将查询结果保存到 Wiki

```text
这个问题的结论值得长期保留。请使用 skills/wiki-update/SKILL.md 的 Query Capture 模式。

根据本次问题选择适用的 Profile，检查原始 Source 证据，
选择合适的现有页面进行补充，生成候选变更并走正常
wiki-lint（内部包含 AI Review）和人工审批流程。
不要直接把当前回答当成已验证知识。
```

普通 Query 不代表用户授权写入 Wiki；只有明确要求保存、沉淀或更新时，才进入 Query Capture。

### 质量检查

```text
对当前候选 Wiki 执行完整 `wiki-lint`。

默认包含确定性检查和 AI Review 两个阶段。检查 Schema、引用、源码版本、Claim-Evidence 对应关系、页面来源映射，以及重要事实是否被源码支持。
输出一份包含两个阶段结果的报告，列出问题、证据和修复建议。不要批准或发布。
```

`wiki-lint` 是通用质量检查入口，按 Analysis Plan / Change Set 中声明的 Profile 范围执行确定性结构/来源检查和 AI Review。AI Review 是当前 Agent 在同一上下文执行的语义自检，不是独立审核。统一报告通过后仍需人工批准。

## 5. 控制分析范围和深度

不需要为分析深度增加新的配置或 Schema。直接在自然语言中说明目标即可。

| 用户描述的分析深度 | 主要关注点 | 常见用途 |
|---|---|---|
| 整体理解 | 项目目的、主要组成、入口、核心执行/数据路径 | 初次接触仓库 |
| 模块理解 | 模块职责、边界、接口、上下游协作 | 熟悉一个子系统 |
| 专题深挖 | 指定调用链、状态变化、数据流、时序、并发或错误路径 | 解决具体工程问题 |

示例：

```text
对当前仓库执行 Ingest，重点理解网络通信模块。
先说明它在项目主流程中的位置，再追踪关键入口和上下游接口。
本次不需要全面分析安全、性能和所有异常分支；
只有主流程依赖这些细节时才继续深入。
```

分析范围可以按仓库、模块、目录、功能或具体问题限定。Agent 应先建立主线，再根据证据和验收目标逐步扩展，不应把“深入分析”理解为全仓库逐文件扫描。

## 6. 控制执行边界

可以明确要求 Agent 在某个阶段停止：

- **Init only**：只初始化，不生成 Wiki 知识。
- **Candidate only**：生成候选内容和 Diff，不执行后续质量门禁。
- **Deterministic-only**：仅在明确要求诊断时跳过 Lint 内部的 AI Review，并标记 AI Review 为 NOT_RUN；这不代表完整质量门禁通过，也不能进入人工审批或发布。
- **Read-only**：只查询，不修改 Wiki。
- **No publication**：完成要求的检查和报告，但不进行人工批准、Git push、merge 或发布。

如果没有指定停止边界，候选知识生产工作按根 Skill 定义的质量流程执行。任何缺失的必需检查都必须标记为 NOT RUN，不能当作 PASS。

## 7. 输出语言与知识质量

- Skill 指令和可复用 Prompt 使用英文维护。
- Wiki 页面、分析报告、Query 回答和面向用户的说明默认使用简体中文。
- 函数名、类型名、路径、配置键、命令、commit SHA 和源码片段保持原样。
- 重要事实必须能追溯到不可变来源版本和可复核的 source locator。
- 明确区分事实、推断、未知、过期和矛盾，不为填满页面而臆造内容。
- 不覆盖人工修改；发现冲突时停止相关写入并报告。
- AI Review PASS 不等于人工批准；批准也不等于授权发布。

## 8. 常见问题

**AI Review 还需要单独调用吗？**

不需要。它已经合并进 `wiki-lint`，确定性检查 PASS 后会在同一次调用中自动执行，并与确定性检查结果写入同一份 Lint Report。

**必须每次都手动指定 Skill 吗？**

不需要。先让 Agent 读取根 `SKILL.md`，普通任务直接用自然语言描述即可。只有需要明确限定阶段或专项执行时，才指定子 Skill 路径。

**可以跳过 Init 直接 Ingest 吗？**

如果已有有效 Source Manifest、源码版本绑定和必要的工作区信息，可以继续 Ingest。首次接入或基线不可信时，应先 Init。

**Query 会自动修改 Wiki 吗？**

不会。Query 默认只读。需要保存回答时，必须明确要求使用 Update 的 Query Capture 模式。

**AI Review 是独立模型或 Subagent 吗？**

不是。当前实现由生成内容的同一个 Coding Agent 在 `wiki-lint` 内部执行 AI Review，并重新打开候选 Wiki 和源码证据。它是自检，不具备独立审核保证。

**AI Review PASS 后会自动发布吗？**

不会。之后仍需人工检查并批准精确候选版本，发布还需要单独的明确授权。

**中断后如何继续？**

让 Agent 重新读取根 `SKILL.md`，并检查 Wiki 中已有的 Analysis Plan、Change Set、Source Manifest 和候选快照。恢复前必须重新验证源码版本、Wiki 基线和快照绑定；不要只依赖上一段对话的记忆。

## 9. 相关文档

- [根入口 Skill](../SKILL.md)
- [Skill Contracts](skill-contracts.md)
- [架构说明](architecture.md)
- [Lint 内部 AI Review 执行规范](ai-review-execution.md)
- [质量门禁](quality-gate.md)
- [语言规范](language-policy.md)
