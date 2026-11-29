# Change Set 进度记录

冻结候选后，在授权 Registry 的 `changes/<change-id>/progress.yaml` 保存当前工作流进度。冻结 Change Set 保存候选初始状态。进度记录只索引现有状态机和阶段产物，阶段产物及其绑定是转换依据。

```yaml
schema_version: 1
change_id: <change-id>
snapshot_binding_ref:
  registry_id: <registry-id>
  binding_id: <binding-id>
  record_path: bindings/<binding-id>/binding.yaml
snapshot_binding_sha256: <expected-binding-digest>
sequence: 0
status: draft
deterministic_checkpoint: null # 或 {path: <registry-relative-path>, sha256: <digest>}
lint_report: null # 或 {path: <registry-relative-path>, sha256: <digest>}
human_decision: null # 同上
publication_record_ref: null # 使用既有发布回执引用结构
updated_at: <ISO-8601-with-timezone>
```

1. 首次冻结后、运行门禁前建立记录。写入者按 Change ID 独占执行，核对当前 sequence，每次更新递增并原子替换。无法建立独占或记录已变化时停止写入。
2. 按状态机检查转换守卫。先持久化对应阶段记录，再更新进度。更新时保留当前绑定，且所有引用必须位于同一授权 Registry 并验证身份、摘要和绑定。进入 `pending_llm_review` 前保存不可变确定性检查点，至少包含 Change ID、绑定引用与摘要、Lint 调用 ID、已检查范围、逐项结果和阶段 PASS。统一报告在调用结束时生成，并通过同一调用 ID 关联检查点。
3. 交接时验证绑定、阶段证据和发布状态。有效 Lint PASS 与匹配的人工 approve 可支持 `approved`。只有实际目标历史与已完成的 Publication Receipt 都验证通过才能推进 `published`。发布尝试细节由 Publication Progress 保存。
4. 阶段产物保存在已授权 Registry 中的候选 Change 记录目录或其发布记录目录。阶段产物已保存但进度落后时，检查这些目录和交接引用，按当前绑定、调用身份和转换守卫识别唯一有效的下一步，再补记。缺失进度时只有在同一绑定的产物可唯一重建状态、且获授权修复时才能重建；冲突、摘要不符或无法确定时阻断，不重新执行已完成的副作用。已知批准失效时按状态机记录 `approval_stale`。
5. 重新绑定前保留旧进度及阶段产物的不可变记录，按状态机进入新候选流程。旧绑定的 PASS 和批准不得转移。归档保持 Registry 相对引用；不得修改已冻结的 Change Set。
