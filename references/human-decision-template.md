# 人工审核决策记录

```yaml
human_decision_id: <stable-decision-id>
change_id: <candidate-change-id>
snapshot_binding_ref:
  registry_id: <registry-id>
  binding_id: <binding-id>
  record_path: bindings/<binding-id>/binding.yaml
snapshot_binding_sha256: <verified-binding-record-digest>
decision: approve # approve | request_changes | reject
reviewer: <authorized-human-identity>
timestamp: <ISO-8601-timestamp>
base_wiki_commit: <full-commit-sha>
candidate_wiki_commit: <full-commit-sha-or-null>
diff_digest: <digest-of-exact-diff>
changed_page_ids:
  - <page-id>
source_manifest_version: 4 # Source Manifest schema_version
source_manifest_digest: <digest>
source_revisions:
  - source_id: <source-id>
    revision_id: <immutable-revision-id>
lint_report_id: <unified-report-id>
lint_report_digest: <sha256-of-unified-report>
comments: "<decision rationale>"
requested_changes: []
waivers:
  - finding_id: <finding-id>
    reason: "<explicit rationale>"
    scope: "<bounded scope>"
    revalidation_condition: "<when this waiver must be revisited>"
publication:
  authorized: false
  published_commit: null
  timestamp: null
  authorization_ref: null # 匹配已审核计划和目标的独立不可变授权
```

## 决策规则

- `approve` 要求检查精确 Diff 和全部必需门禁报告。
- `request_changes` 要求可执行发现，确认后候选返回 draft。
- `reject` 为该 Change ID 的终态；保留记录，新尝试创建关联的新 ID。
- 豁免不能覆盖伪造证据、BLOCKER 或未执行的必需检查。
- 绑定候选、相关来源快照或审核范围变化时批准失效。
- 发布是独立明确操作，必须记录结果 commit。
- 按 docs/snapshot-binding.md 验证绑定，与统一报告使用相同引用 / 摘要。发布授权和进度遵循 docs/publication-recovery.md 与 references/publication-progress-template.md，不在本记录加入自身摘要。
