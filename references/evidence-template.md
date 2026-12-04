# Evidence 记录模板

每个可独立复用的来源观察使用一条 Evidence。Evidence v1 与来源类型无关，定位语义由 Adapter 负责。

```yaml
schema_version: 1
evidence_id: <stable-evidence-id>
source_id: <manifest-source-id>
revision_id: <immutable-revision-id>
locator:
  type: <adapter-defined-locator-type>
  value: <adapter-defined-scalar-or-structured-payload>
evidence_type: <profile-appropriate-evidence-category>
status: valid # valid | unverified | stale | inaccessible | conflicting | redacted
# 可选：
# checked_at: "<ISO-8601 timestamp>"
# excerpt: "<short safe excerpt>"
```

规则：
- Source ID 和 Revision ID 必须在 Manifest 中可解析。
- Locator 类型和载荷必须能由对应 Adapter 在该精确版本解析。
- 不增加 `repository_id`、`commit`、`path` 等来源专属顶层字段。
- 摘录保持简短，秘密 / 敏感值需脱敏。
- 派生工具溯源仅作补充，不替代原始来源定位。
