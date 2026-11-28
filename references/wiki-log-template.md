# Wiki 操作日志模板

创建 `wiki/log.md`，简要说明只追加操作历史。正文使用简体中文，每个实际观察到的操作结果追加一条；初始化不填虚构历史。

```markdown
## [<ISO-8601 timestamp with timezone>] <operation> | <简短描述>

- Event ID：<unique-stable-event-id>
- Run / Change ID：<actual-ID-or-none>
- 结果：<实际运行结果及具体操作结果>
- 范围：<来源 / Profile / 知识页 / 有界任务范围>
- Wiki 快照：<actual-revision-or-uncommitted-worktree-identifier>
- 来源版本：<relevant-Source-IDs-and-Revision-IDs-or-Manifest-reference>
- 页面 / 报告：<现有产物相对链接或明确未保存状态>
- 摘要：<已完成内容、剩余未知和下一步>
- 修正事件：<prior-event-id-only-for-a-correction>
```

操作类型：`init`、`ingest`、`query`、`capture`、`update`、`lint`、`publish`。`lint` 事件记录确定性检查和内部 AI Review。使用真实结果，调用 Lint 不证明两阶段已完成或通过。

不改旧条目。追加按 Event ID 去重；纠错通过新事件，不编辑历史。延后事件保留实际发生时间，并记录后续保存时间。无获授权写入位置时返回事件，不声称已保存。查询日志与冻结快照处理遵循 docs/wiki-maintenance.md。
