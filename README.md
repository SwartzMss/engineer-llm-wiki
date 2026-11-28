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

让具备文件读写、Git 和隔离 Subagent 能力的 Coding Agent 读取根目录 `SKILL.md`，提供源码仓库工作区和独立 Wiki 工作区，并说明希望理解的范围。可以从整个仓库开始，也可以指定模块或具体问题。

当前项目以 Skills / Prompts 作为工作流入口，不提供独立 CLI 或后台服务。Skill 指令和可复用 Prompt 使用英文维护；生成的 Wiki 和面向用户的报告默认使用简体中文。

本项目参考 [Karpathy 的 LLM Wiki 思路](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)，并增加代码证据、版本追溯、增量更新和评审约束。
