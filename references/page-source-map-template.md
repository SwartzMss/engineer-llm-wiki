# Page-Source Map 模板

Map 是增量更新的反向索引，关联每个实质性页面及其依赖的 Claim 和来源版本。原生 Locator 由对应 Adapter 解释，Core 不要求通用 path 字段。

所有工作区使用 Page-Source Map schema version 2，不支持其他代际。

```yaml
schema_version: 2
pages:
  - page_id: <stable-page-id>
    path: wiki/<profile-or-knowledge-scope>/<page>.md
    page_type: <profile-defined-page-type>
    content_status: candidate # candidate | accepted | stale | superseded
    claim_ids:
      - <claim-id>
    source_refs:
      - source_id: <stable-source-id>
        revision_id: <immutable-revision-id>
        evidence_ids:
          - <evidence-id>
        dependency_locators:
          - type: <adapter-defined-locator-type>
            value: <adapter-defined-payload>
          # Git 示例： { type: git.path, value: src/main.cpp }
    # 仅在依赖 / 审核细节已知时加入：
    # depends_on_pages: [<page-id>]
    # last_reviewed_change_id: <change-id>
    # last_reviewed_wiki_commit: <full-commit-sha>
    # last_reviewed_at: <timestamp>
```

## 规则

- 页面状态为 candidate / accepted / stale / superseded，Change Set 批准状态独立追踪。
- 实质性页面必需 `page_id`、`path`、`page_type`、`content_status`、`claim_ids`、`source_refs`。
- 每条来源引用标识精确 Source + Revision 对，Evidence ID 按该对分组。
- 每个 Evidence ID 必须解析到相同来源 / 版本的记录。
- `dependency_locators` 保存影响分析所需的额外已检查依赖，由 Adapter 定义，本身不支持 Claim。仅能补充 Evidence Locator 之外的依赖覆盖时才加入。
- 不在 Core 重复通用路径列表。Git 使用自身 path locator，其他 Adapter 自行定义表示。
- 检查页面及引用来源后才更新。
- 仅在已知时纳入下游页面依赖。
- 已接受或历史知识仍依赖时保留历史版本引用。
- 映射缺失或不完整使影响分析为 PARTIAL，不假定无影响。
