# Wiki 索引模板

默认以简体中文渲染到 `wiki/index.md`。链接相对此文件。这是待填写结构，不是项目知识示例。删除占位行和空分组；空 Wiki 明确说明没有已发布知识。

```markdown
# <Wiki 或知识范围名称>

<Wiki 范围，以及如何区分已发布与候选知识。>

维护指令：[AGENTS.md](../AGENTS.md)
操作历史：[日志](log.md)

## 已接受并发布的知识

### <知识类别>

| Page ID | 页面 | 一句话摘要 | 可选范围 | 内容状态 | 所属变更 / 发布状态 |
|---|---|---|---|---|---|
| <stable-page-id> | [<标题>](<relative-page-path>) | <页面支持的摘要> | <相关 Source / Profile / 变体范围> | accepted | [<change-id>](<relative-change-record-path>) / published |

## 候选、过期和历史知识

| 知识类别 / Page ID | 页面 | 一句话摘要 | 可选范围 | 内容状态 | 所属变更 / 发布状态 |
|---|---|---|---|---|---|
| <类别> / <stable-page-id> | [<标题>](<relative-page-path>) | <有界摘要> | <相关 Source / Profile / 变体范围> | <actual-status> | [<change-id>](<relative-change-record-path>) / <actual-change-status> |
```

快照中每个实质性页面索引一次，不把各 `_meta` 记录、Plan 运行摘要或操作恢复记录当知识页。保留的历史页保持标签与链接；待删除操作不能让已接受页面提前退出导航。可见性由页面**和** Change Set 状态决定，不能只看 Claim 的 `verified`。发布转换与缺失索引回退遵循 docs/wiki-maintenance.md。
