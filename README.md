# Engineer LLM Wiki

一个面向软件与系统工程的轻量知识系统。它让 Coding Agent 自主理解代码、设计文档、测试和其他工程资料，并把值得长期复用的知识沉淀为可查询、可追溯、可持续维护的 Markdown Wiki。

**设计原则：尽量少定义，让 Agent 自己理解工程；只对原始来源、证据和知识维护设定必要约束。**

## 核心模型

- **Raw Sources**：原始代码、设计文档、测试、配置和用户指定的其他资料。通过只读 Adapter 访问，不要求复制整个仓库。当前 Skill 契约支持 Git 和本地文件 / 目录；在线 Wiki 或企业知识库需要实际可用的连接器或专用 Adapter。
- **Revision**：Raw Source 的不可变版本，用于确保同一结论始终指向同一份来源内容。
- **Wiki Pages**：Agent 自主生成和组织的 Markdown 知识。没有强制实体类型、目录树或页面数量。
- **Evidence**：重要结论就近引用 Source、Revision 和精确 Locator。
- **Relations**：普通 Markdown 链接即可表达知识页面之间的关系，不是额外实体。

不强制 Profile、独立 Claim 文件、Evidence YAML、Page-Source Map 或固定的 Module / Topic / Workflow 分类。

## 架构

```text
Raw Sources --read-only--> Ingest / Update --write--> Wiki Pages
      |                                             |
      +----read-only----> wiki-deepquery <----------+
                                                    |
Wiki Pages ------------read-only---------------> wiki-query
```

Raw 是事实核验的原始依据，但不同来源有不同语义：代码用于确认实际实现，设计文档表达设计意图，测试说明其实际验证范围。Wiki 是长期工程认知，不需要提前复制或记录整个代码仓库的所有细节。`wiki-query` 只检索 Wiki；`wiki-deepquery` 才会在问题需要时读取 Raw。

## 推荐工作区

```text
workspace/
├── AGENTS.md              # 可选：本地维护约定
├── sources.yaml           # 多来源时登记来源和当前 Revision
└── wiki/
    ├── index.md           # 导航入口
    ├── overview.md        # 有价值时生成整体概览
    └── ...                # Agent 根据工程内容自主组织
```

这只是推荐起点，不是强制 Schema。简单任务可以不创建 `sources.yaml`；没有实际内容时不创建空目录。Raw Sources 通常位于工作区之外，通过 Git / filesystem Adapter 访问；只有用户明确要求纳入 Wiki 工作区时，才使用 `raw/` 保存资料副本。

来源登记示例：

```yaml
schema_version: 1
sources:
  - id: product-code
    adapter: git
    location: ../product
    revision: <full-commit-sha>
  - id: design-docs
    adapter: filesystem
    location: ../design
    revision: sha256:<inventory-digest>
```

## 知识库与设计产物

Wiki 是可复用的工程知识层，不等同于最终详细设计文档。Web 问答可以直接使用 Wiki；需求分析或详细设计任务可以把 Wiki 作为上下文，再按需回到 Raw 核验并生成独立设计产物。详细设计文档是知识的消费者和任务输出，不需要变成固定 Wiki 页面类型或新的 Profile。

## Skills

| Skill | 职责 |
|---|---|
| `wiki-init` | 建立来源连接、确认版本、准备 Wiki 工作区 |
| `wiki-ingest` | 阅读 Raw，理解工程并生成 Wiki |
| `wiki-query` | 只在 Wiki Markdown 页面中检索和回答 |
| `wiki-deepquery` | 先读取 Wiki，再定向调查 Raw，输出有源码证据的深入分析 |
| `wiki-update` | 根据来源变化重新验证并更新知识 |

Ingest 和 Update 都会在交付候选前自动运行[结构校验](docs/candidate-checks.md#默认候选校验)，并随 Diff 报告结果。

`wiki-query` 与 `wiki-deepquery` 是两个独立入口，而不是自动升级关系：Query 严格 Wiki-only；DeepQuery 使用 Wiki + Raw。两者共享同一套 Source、Revision、Evidence 规则，均不修改 Wiki。无需 Profile 或额外知识模型。

## 快速开始

1. 准备需要分析的代码仓库、设计资料和独立 Wiki 工作区。
2. 让 Coding Agent 读取本仓库根目录的 `SKILL.md`。
3. 描述你希望理解的工程问题。

例如：

```text
帮我理解这个工程，并建立一套长期可维护的 Wiki。

当前代码是最新的；设计文档和其他历史资料可能没有同步。
请先理解系统主线和主要模块，再对照代码、设计资料和历史知识：
识别重复、互补、过期和冲突的内容。

由你决定需要读取哪些资料、知识页面如何组织，以及哪些实现细节值得深入。
重要结论必须引用精确来源版本和位置。不要逐文件罗列，也不要为了覆盖率制造低价值页面。

Raw Sources：
- 代码：<code-path>
- 设计资料：<design-path>
- 其他资料（可选）：<docs-path>

目标 Wiki：<wiki-path>
```

常见操作：

```text
只初始化来源和 Wiki 工作区，不开始知识分析。
```

```text
只基于现有 Wiki 回答这个问题。仅检索 Wiki Markdown 页面，不读取原始代码、设计文档、sources.yaml 或其他 Raw 来源。信息不足时明确说明，不要猜测。
```

```text
请使用 wiki-deepquery 深入调查 <question>。
先阅读 Wiki 建立上下文，再按问题定向读取固定 Revision 的代码、设计文档、配置或测试。
追踪必要的调用链和关键行为，引用精确 Source、Revision 和 Locator。只输出调查结果，不修改 Wiki。
```

```text
代码来源已更新。检查哪些 Wiki 页面可能受到影响，重新验证相关结论并生成候选 Diff。保留人工编辑，不要自行发布。
```

## 质量与安全

- 重要事实能追溯到 Source、不可变 Revision 和 Locator。
- 设计意图、实际实现、测试结果和推断明确区分。
- 证据不足、来源冲突和未检查范围如实披露。
- Raw 默认只读；Wiki 写入只发生在指定工作区。
- `wiki-query` 只读 Wiki；`wiki-deepquery` 只读 Wiki 与授权 Raw；两者都不写入知识库。
- 候选进入人工批准时，对冻结快照执行结构校验、Raw 来源核验和独立 AI Review，由人工决定是否接受。详见[候选校验与审核](docs/candidate-checks.md#进入人工批准时)。
- 只有获得明确授权后才提交、合并或发布。

## 文档

- [总体架构](docs/architecture.md)
- [最小知识模型](docs/knowledge-model.md)
- [Raw Source 与 Adapter](docs/source-model.md)
- [知识质量与审核](docs/quality.md)
- [工作流](docs/workflow.md)
- [普通文件与目录来源](docs/filesystem-source.md)
- [Document Parser](docs/document-parser.md)
- [Skill 使用指南](docs/skill-usage-guide.md)
