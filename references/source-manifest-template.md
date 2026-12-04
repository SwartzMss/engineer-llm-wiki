# 来源清单模板

Manifest 记录逻辑来源及 Wiki 使用的不可变版本。Core 不强制固定来源类型或文件格式列表；各 Adapter 负责版本语义及可选元数据。

所有 Wiki 工作区使用 Source Manifest schema version 1，不支持其他代际。

```yaml
schema_version: 1
manifest_id: <stable-manifest-id>
generated_at: <ISO-8601-timestamp>
sources:
  - id: <stable-source-id>
    name: <display-name>
    adapter: <adapter-id>
    reference: <canonical-remote-or-stable-source-reference>
    access_status: accessible # accessible | inaccessible | unknown
    revisions:
      - id: <immutable-revision-id>
        status: selected # selected | historical | inaccessible | mismatch
        display_ref: <optional-informational-ref>
        observed_at: <optional-ISO-8601-timestamp>
    # 可选 Adapter 元数据，以下字段仅为 Git 示例：
    # adapter_metadata:
    #   workspace_path: .
    #   checkout_status: clean # clean | dirty | uninitialized | inaccessible | mismatch
    #   agents_files:
    #     - path: AGENTS.md
    #       read_status: read # read | not_found | inaccessible | not_read
    #   submodules:
    #     - path: <submodule-path>
    #       source_id: <stable-submodule-source-id>
    #       expected_revision_id: <full-commit-sha>
    #       observed_revision_id: <full-commit-sha-or-omitted>
    #       status: matches_pin # matches_pin | mismatch | uninitialized | inaccessible
```

普通文件 / 目录使用 `adapter: filesystem`；在 `adapter_metadata.revision_inventories` 记录每个引用版本的声明范围、相对路径和 SHA-256 文件摘要。详见 [文件来源契约](../docs/filesystem-source.md)。不要求 Git 仓库或 commit。

## 规则

- `id` 标识逻辑来源，跨版本稳定。同一逻辑 Git 仓库保持相同 Source ID，不从 commit SHA 或检出路径派生。
- `adapter` 标识解析来源与 Locator 的 Adapter，名称可扩展，不定义固定 Adapter 或格式白名单。
- `reference` 是规范、受控来源引用。无安全稳定引用时省略，绝不包含凭据或秘密查询参数。
- 各 `revisions[].id` 为 Adapter 解释的不可变版本。Git 使用完整 SHA，filesystem 使用 `sha256:<inventory-digest>`；分支、标签、时间戳、文件名或标题本身不是不可变版本。
- `selected` 表示当前分析范围，可为明确比较选多个版本。已有 Evidence 引用的版本保留为 `historical`，更新时不删除身份。
- `access_status` 描述可访问性，Git 检出是否干净等专属状态放 `adapter_metadata`。
- 实际检查且可访问的来源至少有一个 `selected` 版本；不可访问或未解析来源可没有。
- `adapter_metadata` 可选且由 Adapter 所有；没有跨 Adapter 实际需求时不提升为 Core 字段。
- 只记录实际选择或检查的来源与版本，不把 Manifest 变成全部可用来源清单。
- 版本无法解析时如实报告限制，不针对它创建 verified Evidence。
- Manifest 不含秘密或环境凭据。
- 不仅从来源元数据推断架构、行为、模块边界或关系。
- 任何 Claim、Evidence、Map、Change Set 或已接受历史仍引用的版本必须保留。
- Git submodule 的父仓库固定版本和实际检出状态放 Adapter 元数据；独立分析时单独建立 Source 条目和 ID。
- 不把 Manifest 变成 Process 清单或覆盖检查表。
