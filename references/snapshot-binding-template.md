# 快照绑定记录

在外部 Registry 的 `bindings/<binding-id>/binding.yaml` 写入不可变 UTF-8/LF YAML。绑定包内的 payload 路径（如 `patch.path`、`publication_plan.path`）相对此文件；`source_manifest.path`、`analysis_plan.path` 和 `files[].path` 相对于 Wiki 仓库根目录。只填实际检查值，最终字节在外部计算摘要，不加入自身摘要。存储、恢复、验证和归档遵循 docs/snapshot-binding.md。

```yaml
schema_version: 1
binding_id: <unique-binding-id>
change_id: <change-id>
created_at: <ISO-8601-with-timezone>
wiki_repository_id: <stable-wiki-repository-id>
base_wiki_commit: <full-commit-sha>
candidate_wiki_commit: null # 基于 commit 时填完整 SHA，基于 patch 时为 null
candidate_tree_oid: <exact-git-tree-oid>
patch:
  path: candidate.patch
  sha256: <sha256-of-exact-binary-patch-bytes>
source_manifest:
  path: wiki/_meta/source-manifest.yaml
  version: 1 # Source Manifest schema_version，摘要标识内容
  sha256: <sha256-of-manifest-bytes-in-candidate>
analysis_plan: null # origin=ingest 时必填：{path: wiki/_meta/changes/<change-id>/analysis-plan.md, plan_id: <stable-plan-id>, sha256: <sha256-of-exact-plan-file-bytes>}
source_revisions:
  - source_id: <source-id>
    revision_id: <immutable-revision-id>
changed_page_ids: []
changed_claim_ids: []
files:
  - path: <wiki-repository-relative-path>
    before: # 新增路径时为 null
      mode: "100644"
      sha256: <sha256-of-base-git-blob-bytes>
    after: # 删除路径时为 null
      mode: "100644"
      sha256: <sha256-of-candidate-git-blob-bytes>
publication_plan: null # 或 {path: publication-plan.yaml, sha256: <exact-bytes-digest>}
```

Change Set、Review、Human Decision 和发布进度中的共同引用形状：

```yaml
snapshot_binding_ref:
  registry_id: <authorized-registry-id>
  binding_id: <binding-id>
  record_path: bindings/<binding-id>/binding.yaml
snapshot_binding_sha256: <expected-record-digest> # 外部报告 / 决策使用；冻结的自引用内容中为 null
```

所有受支持模式都使用 Git blob 字节摘要；不存在的一侧为 YAML null，不是空文件摘要。精确列出补丁变化路径，无操作或排除路径不能隐藏候选变更。验证报告复述解析出的候选 / 来源值，记录各完整性 / 恢复检查是否实际执行；缺失检查不能变成 PASS。
