# 增量更新报告

## 运行元数据

- Run ID：
- Change ID：
- 时间戳：
- 原 Source Manifest 版本 / 摘要：
- 当前 Source Manifest 版本 / 摘要：
- 原 Wiki commit：
- 候选 Wiki commit / Diff 摘要：
- 结果：PASS / PARTIAL / BLOCKED / FAIL
- Origin：source_update / query_capture
- 实际应用 Profile ID：
- 适用时的 Query Capture 记录及获授权发现范围：

## 来源版本变化

| Source ID | 旧 Revision ID | 新 Revision ID | 变化的来源原生 Locator | Adapter 状态 |
|---|---|---|---|---|

Capture 时来源版本可以不变，须明确记录并描述知识变化，不虚构来源变化。Git Adapter 可将变化路径作为原生 Locator 报告；filesystem Adapter 记录文件清单比较的新增、修改、删除路径和范围限制。

## 影响分析

| Evidence ID | Claim ID | Page ID / 路径 | 受影响原因 | 旧状态 | 新状态 |
|---|---|---|---|---|---|

## 依赖页面

| Page ID | 路径 | 依赖原因 | 是否需重验 |
|---|---|---|---|

## 人工编辑冲突评估

- 有人工修改的页面：
- 语义重叠编辑：
- 需人工处理的冲突：
- 拟议三方合并的不重叠变更：

## 批准失效

- 找到的先前批准：
- 批准仍有效 / stale：
- 来源 / Diff / Manifest 绑定比较：
- 理由及影响范围：

## 拟议变更

- 更新页面：
- 重验 Claim：
- 仍 stale / unknown / contradicted 的 Claim：
- Map 变更：
- 报告和 Evidence 记录：
- 索引条目与上下文交叉链接：
- 管理产物路径：
- Capture / update 事件 ID、保存位置和延后事件：

## 质量门禁

- 统一 Lint 结果：PASS / FAIL / PARTIAL / NOT RUN
- 确定性 Lint：PASS / FAIL / PARTIAL / NOT RUN
- AI Review 执行：NOT_RUN / RUNNING / COMPLETED / INVALID
- AI Review 决策：PASS / REVISE / REJECT；没有有效已完成阶段时为 null
- 人工决策：pending / approve / request_changes / reject

## 缺口与恢复

列出不可访问来源、无法界定的影响、未解决冲突及必需后续工作。

## 建议

描述下一安全操作。批准和明确发布前，不将候选描述为已接受或已发布。
