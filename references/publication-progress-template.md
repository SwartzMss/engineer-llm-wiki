# 发布进度记录

精确快照和计划获批且发布获明确授权后，在目标侧副作用前创建。普通工作流或仅审核不创建；重试复用相同 publication ID 和记录。这是候选外可变执行元数据，保存在持久 Registry 的 `publications/<publication-id>/progress.yaml`。副作用前持久化，原子更新，不增加规范工作流状态。遵循 docs/publication-recovery.md；未检查 Git / 产物时，不把布尔值或先前命令响应当作证明。

```yaml
schema_version: 1
publication_id: <stable-publication-id>
change_id: <change-id>
snapshot_binding_ref:
  registry_id: <registry-id>
  binding_id: <binding-id>
  record_path: bindings/<binding-id>/binding.yaml
snapshot_binding_sha256: <expected-binding-bytes-digest>
plan_ref: <binding-bundle-relative-plan-path>
plan_sha256: <expected-plan-bytes-digest>
human_decision_ref: <registry-relative-immutable-decision-path>
human_decision_sha256: <decision-bytes-digest>
publication_authorization_ref: <registry-relative-authorization-path>
publication_authorization_sha256: <authorization-bytes-digest>
target:
  repository_id: <wiki-git-repository-id> # 发布目标，不是 Source ID
  branch: <target-branch>
  expected_start_commit: <full-commit-sha>
prepared_content_commit: null
observed_content_commit: null
prepared_finalization_commit: null
observed_finalization_commit: null
last_verified_target_commit: null
event_id: <publication-id>.publish
event_ref: publications/<publication-id>/publish-event.yaml
event_written: false
completed: false
attempt_report_refs: []
updated_at: <ISO-8601-with-timezone>
```

保存在 Change Set 并传给重试执行的引用为：

```yaml
publication_record_ref:
  registry_id: <registry-id>
  publication_id: <publication-id>
  record_path: publications/<publication-id>/progress.yaml
```

授权并检查具体目标和绑定，不能只有分支名。目标验证及唯一事件写入后 `completed` 才为 true。记录缺失 / 被改、授权撤销、目标分歧或计划外知识差异均停止恢复。重复成功恢复返回已有结果，不新增 commit / 事件。跨尝试保留预分配 ID 和已验证观察。

## 独立不可变发布授权

记录实际人工授权，不修改已绑定 Human Decision。精确字节的摘要保存在 progress，不放自身。同一人工指令可同时批准知识并授权发布；保留实际范围，不重复询问。

```yaml
schema_version: 1
authorization_id: <authorization-id>
change_id: <change-id>
human_authorizer: <authorized-human>
authorized_at: <actual-ISO-8601-timestamp>
human_decision_ref: <registry-relative-decision-path>
human_decision_sha256: <decision-digest>
snapshot_binding_ref:
  registry_id: <registry-id>
  binding_id: <binding-id>
  record_path: bindings/<binding-id>/binding.yaml
snapshot_binding_sha256: <binding-digest>
plan_sha256: <reviewed-plan-digest>
target:
  repository_id: <wiki-git-repository-id> # 发布目标，不是 Source ID
  branch: <target-branch>
  expected_commit: <approved-target-base>
resolved_artifacts:
  - record_id: <preallocated-plan-artifact-id>
    sha256: <actual-immutable-record-bytes-digest>
constraints: [] # 仅记录实际人工约束，不虚构有效期或批准
```

按精确 ID / 路径 / 角色解析计划中每个延后产物，拒绝缺失、重复或多余条目。本授权记录与可变进度不被需要其自身摘要的计划复制，以避免自引用循环。
