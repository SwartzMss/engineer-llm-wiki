# 发布计划模板

仅明确包含发布时创建，普通 Init、Ingest、Query、Update、Lint、仅候选或无发布意图的仅审核工作不生成。以不可变 YAML `publication-plan.yaml` 保存在绑定包中，人工批准前绑定摘要并纳入审核快照。它描述允许的效果，不构成人工授权。遵循 docs/publication-recovery.md；叙述值默认简体中文。

```yaml
schema_version: 1
plan_id: <stable-plan-id>
change_id: <change-id>
target:
  repository_id: <wiki-git-repository-id> # 发布目标，不是 Source ID
  branch: <exact-target-branch>
  expected_commit: <full-pre-publication-commit>
transitions:
  - path: <candidate-page-path> # 适合 Profile 的精确页面路径
    selector: frontmatter.content_status
    before: candidate
    after: accepted
  - path: wiki/_meta/page-source-map.yaml
    selector: pages[page_id=<page-id>].content_status # 声明式唯一 ID 选择器，不是可执行代码
    before: candidate
    after: accepted
  - path: wiki/_meta/changes/<change-id>/change-set.yaml
    selector: status
    before: <actual-frozen-change-status>
    after: published
  - path: wiki/_meta/changes/<change-id>/change-set.yaml
    selector: publication.published_commit
    before: null
    after_from: observed_content_commit
index_transitions:
  - path: wiki/index.md
    page_id: <page-id>
    before_content_status: candidate
    after_content_status: accepted
    before_change_status: <actual-frozen-change-status>
    after_change_status: published
    move_to: accepted-and-published # 已有章节，保留链接、范围和摘要字节
artifacts:
  - role: human_decision # lint_report | human_decision | immutable_payload
    record_id: <preallocated-record-id>
    registry_path: <immutable-approval-or-report-relative-path>
    sha256: null # 已写入则使用固定摘要，否则由发布授权解析
    destination_path: <exact-wiki-archive-path>
```

列出全部额外必需字段转换、记录引用插入和产物复制。每个页面状态转换都按唯一 page ID 配置匹配的 Map 转换；保留其他 Map 字节，拒绝缺失 / 重复匹配或意外前值。选择器表示精确匹配 `page_id`，不执行表达式。未列出的路径 / 字段不获本模板授权。`publication_record_ref` 绑定副作用前分配的稳定定位；`after_from` 只能解析 `observed_content_commit` 或具名预绑定 ID / Locator。不允许任意可执行表达式或宽泛路径通配。索引转换保留摘要和无关行。明确记录预期缺失的目标，已有字节冲突时停止。

冻结后产生的门禁 / 批准产物保存在候选外。计划可在字节存在前声明精确目标和绑定角色 / ID；发布前在独立不可变授权记录中解析摘要。只有声明的 lint_report / human_decision 角色可暂为 null，immutable_payload 不允许。不得将此用于页面正文、Claim、Evidence、任意新增文件、授权自身摘要或可变进度。后续执行记录保持外部，可在之后审计操作镜像。目标 / 角色或知识范围改变须重新审核 / 批准。
