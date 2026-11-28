# Code LLM Wiki

一套以 **Skill / Prompt** 驱动的代码知识沉淀工作流：帮助 AI 理解代码仓库、提取有源码证据支撑的知识，并持续维护工程 Wiki。

## 核心原则

- **Repository-first**：以代码仓库及其固定版本作为默认分析边界。一个仓库可以独立构建 Wiki，不要求先定义 System、Process 或平台模型。
- **问题驱动**：从用户问题、项目目标或代码中自然显现的关键问题出发。AI 先建立整体理解，再按需深入，不按固定清单机械盘点所有细节。
- **轻量知识模型**：默认使用 Repository、Claim、Evidence、Page 和 Page-Source Map。Module、Component、Interface、Workflow、Process、System、Diagram 等仅在代码和问题确实需要时创建。
- **证据优先**：重要事实关联精确源码位置、仓库身份和完整 commit SHA；区分事实、推断、未知、过期和冲突。
- **渐进式深入**：先理解仓库目的、主要结构、关键入口和核心执行路径；只有问题需要时才分析函数、调用关系、时序、并发或安全细节。
- **增量维护**：通过 Page-Source Map 将源码变化映射到受影响的 Claim 和 Wiki 页面。
- **安全发布**：候选知识经过 Lint、独立 Review、人工批准和显式发布后，才能成为正式知识。

## 工作流

```text
Init（确认仓库、版本与 Wiki 工作区）
  -> Ingest（理解仓库并生成第一版知识）
  -> Lint
  -> Independent Review
  -> Human Approval
  -> Explicit Publication
```

日常维护：

- `query`：优先检索已发布 Wiki，并根据问题需要直接检查固定版本源码；综合 Wiki 与源码证据回答，默认只读。
- `update`：根据源码变化或用户要求，更新受影响的知识。

Init 只做轻量初始化和源码版本绑定；Ingest 才是实际的代码理解与知识生成阶段。Ingest 既支持单仓库理解，也支持在问题需要时进行跨仓库分析，不需要单独的 Integrate 阶段。普通仓库不需要先经过 Process 识别，也不需要为每个目录、文件或函数创建页面。

## 默认知识结构

```text
wiki/
  index.md
  repositories/
    <repository>/
      overview.md
      modules/              # 按需
      components/           # 按需
      interfaces/           # 按需
      workflows/            # 按需
  _meta/
    source-manifest.yaml
    claims/
      <claim-id>.yaml
    evidence/
      <evidence-id>.yaml
    page-source-map.yaml
    changes/
```

具体目录可按目标 Wiki 现状调整，不要求每个仓库生成所有目录或实体页面。知识模型是最小存储约定，不是 AI 的提取清单。

## 质量与安全

- 只把源码或可信工程文档能够支持的内容写成事实。
- 不把目录名、文件名、构建依赖或注释单独当作运行时行为证据。
- 不因知识结构需要而臆造任何实体、架构层级或关系。
- 保留未知项、证据冲突和分析范围限制。
- 不覆盖人工修改；遇到冲突先停止并报告。
- 不通过 Lint、独立 Review、人工批准和显式授权，不发布候选知识。

## 使用方式

### 1. 准备工作区

准备以下内容：

- **源码仓库**：需要分析的 Git 仓库。开始前确认工作区干净，并记录希望分析的 commit。
- **Wiki 工作区**：用于保存生成知识的独立目录或仓库。不要把 Wiki 输出直接写回源码仓库，除非你明确选择这种布局。
- **Coding Agent**：能够读取根目录 `SKILL.md`，并具备所需目录的读写和 Git 操作能力。

完整自动质量流程还要求 Coding Agent 宿主支持 **原生 Subagent / 独立 Agent 委托**，能够启动一个全新上下文、读取指定源码和候选 Wiki，并将审核报告返回给主 Agent。具体能力要求见 `docs/independent-review-execution.md`。

### 2. 开始使用

让 Coding Agent 先读取项目根目录的 `SKILL.md`。它是统一入口，会根据任务选择对应 Skill；通常不需要用户手动拼接所有 Prompt。

常见任务可以直接用自然语言提出：

| 任务 | 示例 |
|---|---|
| 初始化 | “对源码目录 `<source-path>` 初始化 Code Wiki，Wiki 保存到 `<wiki-path>`。先完成 Init，不要开始 Ingest。” |
| 首次理解 | “基于已初始化的 Source Manifest，对指定仓库执行 Ingest。先解释仓库目的、主要模块、关键入口和核心执行路径。” |
| 指定问题 | “重点理解这个模块的职责、它与其他模块的边界，以及主流程如何运行；只在必要时深入源码细节。” |
| 查询 | “基于已发布 Wiki 回答这个问题；如果 Wiki 证据不足，再检查固定 commit 的源码。保持只读。” |
| 增量更新 | “根据源码从旧 commit 到新 commit 的变化，分析受影响的 Wiki 页面并提出更新。” |
| 质量检查 | “对当前候选 Wiki 执行 Lint 和独立 Review，报告问题；不要自行批准或发布。” |

路径、仓库 ID、commit 和分析范围应以实际工作区为准，不要使用示例占位符作为真实输入。

### 3. 质量审核与发布

默认候选变更按以下顺序处理：

1. **Lint**：检查结构、Schema、引用、源码版本和证据映射。
2. **Independent Review**：Lint PASS 后，由主 Agent 自动委托独立 Reviewer。
3. **Human Approval**：人工检查候选差异和审核报告，决定是否批准。
4. **Explicit Publication**：只有获得明确授权后，才发布 Wiki 变更。

Review 不是主 Agent 在原对话里重新检查自己的答案。Reviewer 必须使用新的隔离上下文，独立检查候选 Wiki、Claim/Evidence 和固定版本源码，并返回 `PASS`、`REVISE` 或 `REJECT`：

- `PASS`：没有 BLOCKER / MAJOR 问题，可以进入人工审批。
- `REVISE`：主 Agent 修复问题，重新执行 Lint，并对新的候选版本启动一次全新的 Review。
- `REJECT`：当前 Change Set 终止，保留审核记录。

**宿主能力限制：** Skill / Prompt 本身不能创建新的模型上下文。如果 IDE 或 Coding Agent 不支持原生 Subagent 委托，或无法证明 Reviewer 使用了独立上下文，Review 状态必须记为 `NOT_RUN`，整体结果为 `BLOCKED`。不得把同一上下文的自我检查冒充独立 Review，也不得在 Review 未通过时进入人工审批或发布。详见 `docs/independent-review-execution.md`。

人工审批和发布授权始终由用户掌握；AI Review 的 PASS 不等于人工批准。

当前项目以 Skills / Prompts 作为工作流入口，不提供独立 CLI 或后台服务。Skill 指令和可复用 Prompt 使用英文维护；生成的 Wiki 和面向用户的报告默认使用简体中文。

本项目参考 [Karpathy 的 LLM Wiki 思路](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)，并增加代码证据、版本追溯、增量更新和评审约束。
