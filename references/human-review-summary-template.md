# 人工审核摘要

## 1. 决策概览
- Change ID：
- 目的：
- 范围（来源 / Profile / 受影响页面 / 相关变体）：
- Wiki 基础 commit：
- 候选 commit / 精确 Diff 摘要：
- 快照绑定引用及验证摘要：
- Manifest 版本 / 摘要：
- 候选 Change Set 状态：
- 审核包时间戳：
- 统一 Lint 结果 / 报告 ID 和摘要（含确定性与 AI Review）：
- 报告中的 AI Review 决策：
- 整体状态：READY FOR HUMAN DECISION / NOT READY
- 剩余阻断发现：
- 需要人工决策数：<无则为 0>

不预选人工决策。READY FOR HUMAN DECISION 要求全部必需检查执行且通过、有效 AI Review PASS，以及无未解决 BLOCKER / MAJOR。

## 2. 自动检查内容
| 领域 | 结果 | 范围 / 数量 | 报告或证据 |
|---|---|---|---|
| 来源版本 / 访问 / Manifest | | | |
| Schema / ID / 引用 / 校验和 | | | |
| Locator / 链接 / Map | | | |
| 其他确定性 Lint | | | |

列出 NOT RUN 项及理由。必需检查 NOT RUN 表示 NOT READY，人工审核者不能豁免。

## 3. AI Review 摘要
- 审核页面 / Claim / 关系：
- 覆盖来源和相关变体：
- 审核决策：
- BLOCKER / MAJOR：
- 已修复的可修复发现：
- 剩余 MINOR / INFO：
- 审核限制：

同上下文审核须区分可修复发现和真正人工决策，不在摘要逐一重复所有通过的 Claim 或代码符号。

## 4. 变更范围
| Page ID | 路径 | 变更摘要 | 影响 Claim | 依赖页面 | 风险 / 影响 |
|---|---|---|---|---|---|

## 5. 必需人工决策
只包含符合 docs/human-escalation-policy.md 的决策。不需要额外领域决策时留空。
| Decision ID | 所需决策 | 来源 / 审核无法解决的原因 | 未解决影响 | 证据 / 不同解释 | 安全回退 |
|---|---|---|---|---|---|

不把常规实现事实、每个可选实体、可修复发现或非阻断未知项作为确认请求。

## 6. 非阻断未知及已接受限制
| 条目 / 范围 | 当前状态 | 非阻断理由 | 对结论 / 页面的影响 | 重验触发条件 |
|---|---|---|---|---|

未解决项明确保持 Unknown，不暗示已验证。

## 7. 来源快照与证据详情
| Source ID | 不可变 Revision ID | 相关 Locator | 适用时的变体范围 | Evidence 引用 |
|---|---|---|---|---|

- 完整 Claim-Evidence 映射：
- Map 条目：
- 绑定重建和完整性结果：
- 统一 Lint Report：
- 先前请求、发现、豁免和处理结果：

审核者必须能访问完整 Diff 和来源 / Evidence 记录。不要求人工重新解析每个来源单元或重开所有已机械验证 Locator。

## 8. 人工决策
- 决策：approve / request_changes / reject
- 审核者：
- 时间戳：
- Human Decision ID：
- 理由：
- 请求修改 / 豁免：
- 明确接受的非阻断限制：

一个决策适用于精确绑定 Change Set。批准不能豁免缺失必需检查、伪造证据或未解决 BLOCKER / MAJOR。

## 9. 发布
- 已审核发布计划引用 / 摘要和目标仓库 / 分支：
- 明确发布授权：yes / no
- 已启动时的进度引用与观察到的完成情况：
- 已发布 commit：
- 发布时间戳：

批准与发布授权是独立动作。没有对已审核计划和目标的明确授权，不得发布。
