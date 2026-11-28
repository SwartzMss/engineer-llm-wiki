> **范围：** 本文定义共享的 Claim / Evidence / Page-Source Map 契约。每个 Wiki 工作区都必须同时使用 Evidence v2、Page-Source Map v2 和 Source Manifest v4。

# Claim、Evidence 与 Page-Source 映射

## 1. 目的

本文定义可供人阅读的 Wiki 陈述与支撑它的精确来源版本、定位之间的追溯模型。仅在页面末尾列出参考资料是不够的：重要 Claims **必须**映射到具体 Evidence 记录。

## 2. 规范存储位置

当前 Wiki 目录布局中，存储位置如下：

- Source Manifest：\`wiki/_meta/source-manifest.yaml\`
- 每条 Claim：\`wiki/_meta/claims/<claim-id>.yaml\`
- 每条 Evidence：\`wiki/_meta/evidence/<evidence-id>.yaml\`
- Page-Source Map：\`wiki/_meta/page-source-map.yaml\`
- Change Set 和运行报告：\`wiki/_meta/changes/<change-id>/\`

面向人的 Wiki 页面通过 frontmatter 或行内元数据引用稳定的 Claim ID。不要在多个页面中重复存储完整的 Claim / Evidence 记录；应链接到规范记录。

为绑定审核结果，按以下规则计算摘要：

- \`source_manifest_digest\`：对已提交的 \`wiki/_meta/source-manifest.yaml\` 的精确 UTF-8 字节（LF 换行）计算 SHA-256。
- \`diff_digest\`：对以下命令的精确输出字节计算 SHA-256：\`git diff --binary --no-ext-diff --no-renames <base_wiki_commit> <candidate_wiki_commit>\`。

两个摘要都必须保存在 Change Set 和 Human Decision 记录中；不要把自引用摘要写入 Manifest 自身。

对于未提交候选以及外部绑定存储，遵循 [人工审核规范](human-review.md)第 4 节。通过临时 Git index 纳入新增 / 删除文件，并将生成的 patch 摘要保存在其自身输入数据之外。冻结后的 Change Set 可以引用不可变的外部绑定记录，而不必嵌入自己的 commit / digest；报告和决策使用解析后的值。

## 3. Claim（观点）

Claim 是一条原子化、可审核的陈述。如果一个段落包含多个可以独立验证的事实，应拆分为多条 Claim。Claim 结构刻意保持精简；任务级领域属性放在页面中，或通过有充分理由的扩展定义，不要把它们设为每条 Claim 的必需字段。

最少必需字段：

| 字段 | 必需 | 含义 |
|---|---|---|
| \`claim_id\` | 是 | 稳定 ID，在当前 Wiki 内唯一 |
| \`statement\` | 是 | 一条原子化事实陈述，默认使用简体中文 |
| \`scope_type\` | 是 | 稳定的范围类型，通常为 \`source\` 或 \`page\`；已有 Profile 定义的值（例如 \`repository\`）仍然有效 |
| \`scope_id\` | 是 | 被限定实体的稳定 ID |
| \`status\` | 是 | 使用 docs/state-machine.md 定义的 Claim 状态 |
| \`evidence_refs\` | 是 | Evidence ID 及其 \`supports\` / \`contradicts\` / \`qualifies\` 关系；仅当 Claim 明确为 Unknown 且说明证据缺口时才允许为空 |

条件性 / 推荐字段：

| 字段 | 何时填写 | 含义 |
|---|---|---|
| \`reasoning\` | 当状态为 \`inferred\` 时必需 | 明确的推理链 |
| \`assumptions\` | 推断依赖假设时 | 可能改变结论的假设 |
| \`limitations\` | 证据不完整、间接或有范围限制时 | 适用范围和置信边界 |
| \`last_verified_at\` | 完成证据验证后推荐填写 | 最近一次验证时间 |

修改陈述措辞时，Claim ID **必须**保持稳定。只有底层事实或范围发生实质变化时，才创建新 ID。

## 4. Evidence 记录

核心字段与条件字段：

| 字段 | 必需 | 含义 |
|---|---|---|
| \`evidence_id\` | 是 | 稳定的证据标识 |
| \`schema_version\` | 是 | 必须恰好为 \`2\` |
| \`source_id\` | 是 | Source Manifest 中的 Source ID |
| \`revision_id\` | 是 | 属于该 Source 的不可变 Revision ID |
| \`locator.type\` | 是 | Adapter 定义的 Locator 类型 |
| \`locator.value\` | 是 | Adapter 定义的来源原生定位载荷 |
| \`evidence_type\` | 是 | 有意义的证据类别，例如 implementation、declaration、configuration、static_analysis、documentation、test 和 history。该值可扩展，不是全局枚举 |
| \`status\` | 是 | 使用 docs/state-machine.md 定义的 Evidence 状态 |
| \`checked_at\` | 推荐 | 最近一次解析该 Locator 的时间 |
| \`excerpt\` | 可选 | 简短的支撑性摘录；敏感内容应省略或脱敏 |

Evidence 与 Claim 的关联还**必须**声明关系类型：\`supports\`、\`contradicts\` 或 \`qualifies\`。

### 可选的派生工具来源信息

如果 Evidence 依赖外部分析器或生成的分析产物，应保留原始 Source ID、Revision ID 和 Locator，并且只添加复现派生观察结果所需的来源信息：

- \`analysis_tool\`：工具或 Provider 名称。
- \`analysis_tool_version\`：可用时填写精确版本或 Revision。
- \`analysis_artifact_ref\`：产物路径及其精确记录定位。
- \`analysis_configuration\`：仅当相关配置会影响结果时，填写配置或摘要。

派生产物只能补充来源证据，不能替代来源证据。重要发现必须对照原始来源验证后，才能作为事实处理。

## 5. Claim 与 Evidence 的关联规则

- Evidence 必须支撑 Claim 的精确措辞，而不只是涉及相同主题。
- 描述行为的 Claim 应优先使用实现、配置和测试证据，而不是注释或 README 文本。
- 声明只能证明接口已声明，不能证明它在运行时被调用。
- 运行时交互、通信路径和执行顺序等 Claim，需要与这些关系相匹配的证据。
- 如果 Claim 仅适用于某个构建、运行时或部署变体，必须写明精确范围，并引用针对该变体检查的证据。
- 不得将发现泛化到尚未检查的其他变体。
- 否定性 Claim 必须说明有界搜索范围和方法。相比全系统断言，应优先明确指出检查过的 Source 和 Revision。
- 推断型 Claim 必须公开推理链和假设。
- 外部分析器证据必须标识 Provider 和精确版本、Source ID / Revision ID、分析范围、产物定位以及已知解析限制。不得把未解决或启发式匹配视为已验证关系。
- Mermaid 图通过语法校验不构成语义证据；每条重要边都必须映射到有来源支撑的关系 Claims / Evidence。
- Unknown Claim 必须指出缺失的证据或尚未解决的问题。
- 不得将秘密、Token、私钥、个人数据或敏感载荷复制到 Evidence 摘录中。必要时保留 Locator，并将 Evidence 标记为已脱敏。

## 6. 可选实体范围

Claim 通常使用 \`scope_type: source\` 或 \`scope_type: page\`；当 \`repository\` 范围有意义时，Code Profile 可以使用它。只有在存在相应的可选 Profile 定义实体页面 / 记录，并且这样做能改善追溯时，才使用其他范围类型。默认不要创建跨实体映射记录。

如果配置或运行时变体会影响某项发现，应在 Claim 陈述或其 limitations 中说明精确变体，并引用针对该变体检查的证据。不要仅为保存一次性差异而创建全局变体分类体系。

## 7. Page-Source Map（页面-来源映射）

Page-Source Map 是增量更新所使用的反向索引。它将每个 Wiki 页面映射到页面包含的 Claims，以及页面依赖的精确 Source / Revision 对和来源原生依赖。

每个实质性页面的必需字段：

- \`page_id\`、\`path\`、\`page_type\` 和 \`content_status\`
- 页面中的重要 Claim 对应的 \`claim_ids\`
- \`source_refs\`：包含 \`source_id\`、\`revision_id\` 和相关 Evidence ID；可选的 \`dependency_locators\` 用于补充尚未由 Evidence 表示、但已检查过的依赖

条件性 / 可选字段：

- 只有在已知下游页面依赖时，才填写 \`depends_on_pages\`。
- 有审核元数据时，填写 \`last_reviewed_change_id\`、\`last_reviewed_wiki_commit\` 和 \`last_reviewed_at\`。

只有在页面及其引用的来源都已实际检查后，才**允许**更新 Page-Source Map 条目。不得创建占位引用或推断依赖。仅全局更新所有 Source Revision 并不足够。

## 8. 增量失效

来源发生变化时：

1. 要求对应 Adapter 比较旧版和新版不可变 Revision。
2. 获取已变化的来源原生 Locator，或明确的“影响未知”结果。
3. 根据这些 Locator 查找受影响的 Evidence 和 Page-Source Map 依赖。
4. 将受影响 Evidence 标记为 stale，并将受影响 Claims 标记为 stale，直到重新验证。
5. 沿 Page-Source Map 依赖关系遍历，找出所有受影响的下游页面。
6. 重新检查变化的来源及其上下文。
7. 在可行时，重新验证受影响接口和关系的两端。
8. 只更新受影响页面；保留无关的人工编辑。
9. 针对影响范围重新运行完整 Lint Skill，包括确定性检查和 AI Review 阶段。
10. 针对新的候选快照重新取得人工决策。

如果无法可靠地将变化路径映射到知识依赖，应将影响范围标记为未知，并保守地扩大审核范围。

## 9. Schema 校验

- 有效工作区必须同时使用 Manifest v4、Evidence v2 和 Page-Source Map v2。
- 每条 Evidence 都使用 \`source_id\`、\`revision_id\` 和 Adapter 定义的 \`locator\`；\`repository_id\`、\`commit\` 或 \`path\` 等来源专属顶层别名不属于 Core Evidence 结构。
- Page-Source Map 中的每个来源引用都使用 \`source_id\` 和 \`revision_id\`，并且必须能够解析到对应的 Evidence 记录。
- 不受支持或彼此不匹配的 Schema 代际均为 INVALID；Skills 不得回退到旧字段别名，也不得自动迁移。

## 10. 示例

\`\`\`yaml
claims:
  - claim_id: repo.sample.startup.001
    statement: "该仓库通过配置文件注册指定的服务入口。"
    scope_type: source
    scope_id: sample-repo
    status: verified
    evidence_refs:
      - evidence_id: ev.sample.config.001
        relation: supports
    limitations: "仅适用于记录的 source revision。"

evidence:
  - evidence_id: ev.sample.config.001
    schema_version: 2
    source_id: sample-repo
    revision_id: "<40-character-full-commit-sha>"
    locator:
      type: git.line_range
      value:
        path: "config/service.yaml"
        start_line: 12
        end_line: 24
    evidence_type: configuration
    status: valid
    checked_at: "YYYY-MM-DDThh:mm:ssZ"
\`\`\`

以上值仅为示意占位符，不代表任何真实项目的事实。
