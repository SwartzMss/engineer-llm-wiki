# 目标 Wiki AGENTS.md 模板

在目标 Wiki 根目录 `AGENTS.md` 渲染本章节，保留管理区外文本。路径和包溯源根据实际检查输入填写，面向用户正文默认简体中文。本模板用于 Wiki，不安装到来源仓库。保留 `CODE_LLM_WIKI_START` / `CODE_LLM_WIKI_END`：它们是更新管理区的稳定标识，不是面向用户的产品名。

```markdown
<!-- CODE_LLM_WIKI_START -->
## 工程 LLM Wiki 维护

### 入口

- Wiki 根目录：<repository-relative-wiki-root>
- 导航：<wiki-root>/index.md
- 操作时间线：<wiki-root>/log.md
- 来源清单：<wiki-root>/_meta/source-manifest.yaml
- 来源 / 页面依赖：<wiki-root>/_meta/page-source-map.yaml
- 变更与审核记录：<wiki-root>/_meta/changes/
- 完整工作流包：<repository-url-or-versioned-bundle-location>
- 包版本 / 摘要：<verified-revision-or-snapshot-digest-and-dirty-provenance>
- 包入口：SKILL.md
- 查询日志策略：`query_logging: disabled`
- 记录 Registry：<registry-id-and-portable-workspace-relative-or-shared-locator>

### 回答问题

先读选定已接受 Wiki 版本的索引，再读相关页面和 Claim/Evidence。只有所属 Change Set 为 published 时才使用 accepted 页面。验证底层 Source / Revision 对和 Adapter Locator，识别 stale、inferred、unknown 或冲突信息。引用 Source ID、不可变 Revision ID 和精确原生 Locator。Git 来源包括仓库、完整 commit、路径及行号 / 符号 / 配置定位；filesystem 来源包括 Source ID、清单 Revision 和文件 Locator。

对每个已发布变更解析持久回执，要求验证已完成发布且匹配选定 Wiki 历史。回执缺失、不完整或不匹配时不暴露该变更新知识。需要此检查时读取完整包的 docs/publication-recovery.md。

Query 默认只读，包括索引和日志。导航不完整时搜索相关页并披露缺口，不修复文件。明确只读请求优先于日志策略。明确启用查询日志时，只追加脱敏事件，不授权知识编辑、提交或发布。

### 保存和维护知识

用户要求保存答案时，加载完整工作流包并使用 Query → Update 的 query-capture 模式。优先扩展合适页面。每条新结论链接原始证据，保留不确定性，准备 draft Change Set 及索引、交叉链接、Map 更新。

来源变化时，用原 Manifest / Map 和新不可变来源版本执行 Update。只读来源，保留来源内容、Adapter 元数据、人工 Wiki 编辑和已接受历史。人工变更冲突时报告，不替换其文本。

知识修改前加载包内适用 Schema、维护、状态、证据和质量规则。无法定位时解释缺失依赖，不虚构流程。本地指令仍支持只读导航和回答。

冻结候选在各必需门禁及恢复时加载 docs/snapshot-binding.md，验证稳定 Registry 引用、预期摘要、载荷及重建树。发布 / 重试加载 docs/publication-recovery.md，检查持久进度和实际目标历史，只执行缺失且获授权操作。迁入已验证归档时保留包 ID 和字节。

### 检查与发布

生成内容保持 candidate，直到统一 Lint 完成确定性检查和同上下文 AI Review，再经人工批准与明确授权发布。AI Review 重开候选和固定证据，但共享生成上下文，不是独立验证。缺失检查是 NOT RUN，不是 PASS。保持精确 Wiki / 来源绑定，不自行批准或静默推送 / 合并。

随候选页面同步导航。按只追加事件 ID 记录实际操作。统一 Lint 向编排方返回包含两阶段结果的一个事件，不修改输入。冻结后事件写到审核快照外，之后按已有授权协调。不得仅为增加日志改变已批准 Diff。

面向人的知识与报告默认简体中文。标识、路径、Schema 键、状态枚举和来源摘录保持原样。
<!-- CODE_LLM_WIKI_END -->
```
