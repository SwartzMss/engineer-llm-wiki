# Code LLM Wiki

一套以 **Skill / Prompt** 驱动的代码知识沉淀工作流：帮助 AI 理解代码仓库、提取有源码证据支撑的知识，并持续维护工程 Wiki。

## 核心原则

- **Repository-first**：以代码仓库及其固定版本作为默认分析边界。一个仓库可以独立构建 Wiki，不要求先定义 System、Process 或平台模型。
- **问题驱动**：从用户问题、项目目标或代码中自然显现的关键问题出发。AI 先建立整体理解，再按需深入，不按固定清单机械盘点所有细节。
- **轻量知识模型**：默认使用 Repository、Claim、Evidence、Page 和 Page-Source Map。Module、Component、Interface、Workflow、Diagram 等概念仅在代码和问题确实需要时创建。
- **证据优先**：重要事实关联精确源码位置、仓库身份和完整 commit SHA；区分事实、推断、未知、过期和冲突。
- **渐进式深入**：先理解仓库目的、主要结构、关键入口和核心执行路径；只有问题需要时才分析函数、调用关系、时序、并发或安全细节。
- **增量维护**：通过 Page-Source Map 将源码变化映射到受影响的 Claim 和 Wiki 页面。
- **安全发布**：候选知识经过统一 Lint（确定性检查 + AI Review）、人工批准和显式发布后，才能成为正式知识。

## 工作流

```text
Init（确认仓库、版本与 Wiki 工作区）
  -> Ingest（理解仓库并生成第一版知识）
  -> Lint（Deterministic Checks -> AI Review）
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
- 不通过统一 Lint（包含 AI Review）、人工批准和显式授权，不发布候选知识。

## 使用方式

### 快速开始

1. 准备源码仓库和独立 Wiki 工作区，确认源码 commit。
2. 让 Coding Agent 读取本项目根目录的 `SKILL.md`。
3. 直接用自然语言描述任务；根 Skill 会根据目标选择具体 Skill。

例如：

```text
帮我理解这个仓库。先说明项目目的、主要模块、
关键入口和核心执行流程。先建立整体认识，不要逐文件罗列。
```

需要精确控制阶段时，可以显式指定子 Skill：

```text
请使用 skills/code-wiki-init/SKILL.md。
源码目录：<source-path>
Wiki 目录：<wiki-path>
本次只执行 Init，不要开始 Ingest。
```

### Skill 导航

| Skill | 用途 |
|---|---|
| 根入口 `SKILL.md` | 任务识别、自动路由和公共约束 |
| `code-wiki-init` | 初始化源码版本和 Wiki 工作区 |
| `code-wiki-ingest` | 理解仓库并生成证据驱动的 Wiki |
| `code-wiki-query` | 查询已发布知识，默认只读 |
| `code-wiki-update` | 增量更新或按请求保存知识 |
| `code-wiki-lint` | 完整质量检查：确定性结构/来源检查 + 同上下文 AI Review，统一输出 Lint Report |

完整的 Skill 调用方式、可复制示例、分析范围控制、阶段边界和常见问题见 [Skill 使用指南](docs/skill-usage-guide.md)。

### 3. 质量审核与发布

默认候选变更只需调用一次 `code-wiki-lint`，内部自动执行两个阶段：

1. **Deterministic Lint**：检查结构、Schema、引用、源码版本、证据映射和工作流状态。
2. **AI Review**：确定性检查 PASS 后，由当前 Agent 在同一上下文重新检查候选 Wiki、Claim/Evidence 和固定版本源码，重点发现事实错误、证据不匹配、主流程遗漏和页面矛盾。
3. **Human Approval**：人工检查候选差异和统一 Lint Report，决定是否批准。
4. **Explicit Publication**：只有获得明确授权后，才发布 Wiki 变更。

Deterministic Lint 与 AI Review 各自保留独立结果，但合并在同一份 Lint Report 中。AI Review 结果为 `PASS`、`REVISE` 或 `REJECT`：

- `PASS`：没有 BLOCKER / MAJOR 问题，可以进入人工审批。
- `REVISE`：主 Agent 修复问题，对新候选版本重新执行完整 Lint（两个阶段都重跑）。
- `REJECT`：当前 Change Set 终止，保留统一 Lint Report。

**Review 边界：** AI Review 与生成共用同一上下文，只能视为 AI 自检，不能声称具备独立审核能力。不要求 Subagent、第二个对话或独立模型。只有用户明确要求 deterministic-only 诊断时才允许跳过 AI Review；此时不能得到总体质量门禁 PASS，也不得进入人工审批或发布。详见 `docs/ai-review-execution.md`。

人工审批和发布授权始终由用户掌握；AI Review 的 PASS 不等于人工批准。

当前项目以 Skills / Prompts 作为工作流入口，不提供独立 CLI 或后台服务。Skill 指令和可复用 Prompt 使用英文维护；生成的 Wiki 和面向用户的报告默认使用简体中文。

本项目参考 [Karpathy 的 LLM Wiki 思路](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)，并增加代码证据、版本追溯、增量更新和评审约束。
