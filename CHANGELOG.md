# 变更日志

## Unreleased — 首版能力

项目尚未发布首个版本。本节概括当前能力；正式发布后按版本记录影响使用者的变化。

- 提供 `wiki-init`、`wiki-ingest`、`wiki-query`、`wiki-update` 和 `wiki-lint` 五个工作流。
- Skill、Profile 和模板说明统一使用简体中文；机器标识、字段、状态值、命令和来源摘录保留原值。
- 通过 Git Adapter 读取固定版本的代码和可读取的工程文档，并使用 Code、Spec / Design、Architecture Synthesis 视角组织知识。
- 使用来源无关的 Page、Claim、Evidence、Source Manifest 和 Page-Source Map，保存精确来源定位与增量更新依赖。
- 统一存储格式为 Manifest v4、Evidence v2 和 Page-Source Map v2；按明确规则检查来源版本、Locator 与记录一致性。
- 支持已发布知识的只读查询、有界来源核验，以及明确请求后的 Query Capture。
- 将确定性检查与同上下文 AI Review 合并到一次 Lint 调用，保留精确快照上的人工批准与显式发布授权。
- 使用快照绑定、发布计划和持久化回执支持可恢复发布，保持页面、Map 和索引状态一致；部分页面更新保留其余页面的有效发布归属。
- 维护知识索引、上下文链接、操作日志和人工编辑；保留知识来源及审核发布记录。
- 提供手工验收矩阵和合成恢复夹具；夹具与检查说明不代表完整工作流已经验证。

当前范围和使用方式参见 [README](README.md)，设计理由参见 [当前设计原则](docs/decisions.md)。
