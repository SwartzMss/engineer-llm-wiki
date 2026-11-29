# Change Set 记录模板

**规范路径：** `wiki/_meta/changes/<change-id>/change-set.yaml`。

Change Set 将一次拟议更新组织为统一 Lint（确定性检查与 AI Review）、人工决策和发布流程。使用规范 Source ID / Revision ID 引用形状，绑定 Manifest schema version 4。

```yaml
change_id: <stable-change-id>
purpose: "<bounded change description>"
origin: source_update # init | ingest | source_update | query_capture | maintenance
query_capture_path: null
analysis_plan_ref: null # origin=ingest 时必填：{plan_id: <stable-plan-id>, path: wiki/_meta/changes/<change-id>/analysis-plan.md}
changed_artifact_paths: []
status: draft
run_outcome: null # PASS | PARTIAL | BLOCKED | FAIL
review_execution_status: NOT_RUN
review_decision: null
review_invocation_id: null
created_at: <ISO-8601-timestamp>
updated_at: <ISO-8601-timestamp>
base_wiki_commit: <full-commit-sha>
candidate_wiki_commit: null
diff_digest: <digest-or-null>
snapshot_binding_ref:
  registry_id: <registry-id>
  binding_id: <binding-id>
  record_path: bindings/<binding-id>/binding.yaml
snapshot_binding_sha256: null
changed_pages:
  - page_id: <page-id>
    path: <wiki-relative-page-path>
changed_claim_ids: []
source_manifest:
  version: 4 # Source Manifest schema_version
  digest: <manifest-digest>
relevant_source_revisions:
  - source_id: <source-id>
    revision_id: <immutable-revision-id>
impact:
  dependent_pages: []
  impact_assessment: "<bounded impact summary>"
reports:
  init_report_id: null
  update_report_id: null
  lint_report_id: null
  lint_report_digest: null
human_decision_id: null
publication:
  authorized: false
  published_commit: null
  published_at: null
publication_record_ref: null
supersedes_change_id: null
```

## 规则

- 每次实质性新候选尝试建立新 Change Set。
- 精确候选 Diff 和 changed_artifact_paths 包含管理文件变化。
- `origin: ingest` 时，`analysis_plan_ref` 必须指向规范路径并与 Plan frontmatter / Snapshot Binding 一致；`changed_artifact_paths` 必须包含该 Plan 路径。其他 origin 的 `analysis_plan_ref` 必须为 null。
- rejected Change Set 保持不可变，重试用新 ID 并关联被拒前身。
- 批准绑定候选 / 基础版本、Diff 摘要、变化页面、Manifest 版本 / 摘要、相关来源 / 版本对，以及统一报告 ID / 摘要。
- 批准后实质变化使批准 stale。
- 人工明确授权发布前，不授权发布或设置 published_commit。
- 发布被记录前候选不是已接受知识。
- 精确绑定和安全重试遵循 docs/snapshot-binding.md 与 docs/publication-recovery.md。
