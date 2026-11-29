# Lint 报告

## 1. 运行元数据

- Lint Report ID：
- Run ID：
- 时间戳：
- 候选 Change ID：
- 快照绑定引用 / 预期摘要：
- 绑定验证和候选重建结果：
- Wiki 基础 commit / 候选 commit 或精确 Diff 摘要：
- Manifest 版本 / 摘要：
- 来源 / Profile / 页面范围：
- 实际 Profile ID：
- Ingest Analysis Plan（适用时）：规范路径 / Plan ID / 精确文件 SHA-256 / Binding 验证结果：
- 运行结果：PASS / PARTIAL / BLOCKED / FAIL
- 整体质量门禁：PASS / FAIL / PARTIAL / BLOCKED

## 2. Phase 1：确定性 Lint

- 执行：COMPLETED / NOT_RUN
- 结果：PASS / FAIL / PARTIAL / NOT_RUN

| 检查 ID | 检查 | 结果 | 范围 | 证据 / 精确位置 | 发现 |
|---|---|---|---|---|---|
| LINT-001 | 必需文件与 Schema | | | | |
| LINT-002 | 稳定 ID 与元数据 | | | | |
| LINT-003 | Manifest 与不可变来源版本 | | | | |
| LINT-004 | Claim-Evidence 映射 | | | | |
| LINT-005 | Locator 解析 | | | | |
| LINT-006 | Map 一致性 | | | | |
| LINT-007 | 内部链接与引用 | | | | |
| LINT-008 | 声明的关系端点、类型和范围 | | | | |
| LINT-009 | 声明的 Claim / Evidence 状态 | | | | |
| LINT-010 | 秘密 / 敏感数据扫描 | | | | |
| LINT-011 | 本地入口、策略和包溯源 | | | | |
| LINT-012 | 索引覆盖、摘要、页面 / 变更可见性、交叉链接 | | | | |
| LINT-013 | 只追加日志与快照隔离 | | | | |
| LINT-014 | Capture 范围与原始证据 | | | | |

每个 NOT RUN 项说明原因及是否阻止继续。不适用检查说明精确范围理由。

## 3. Phase 2：AI Review

- 执行状态：NOT_RUN / RUNNING / COMPLETED / INVALID
- 决策：PASS / REVISE / REJECT / null
- 审核模式：same_context_self_review
- 与生成同上下文：true / false
- 独立验证：false
- 只读：true / false
- 已审核页面 / Claim / 关系：
- 已重开的相关来源版本：
- 排除或不可访问范围：
- 明确限制：本阶段与生成 Agent 共用上下文，不构成独立验证。

### AI Review 发现

| Finding ID | 严重度 | 页面 / Claim | 精确陈述 | 已检查证据 | 问题 | 必需修正 | 修复责任方 | 是否需人工决策 |
|---|---|---|---|---|---|---|---|---|

严重度：BLOCKER / MAJOR / MINOR / INFO。修复责任方：Generation Agent / Human / None。

### 人工升级分诊

- 生成方修复项：
- 必需人工决策（仅无法通过进一步检查解决的重要决策）：
- 非阻断未知 / 限制：
- 明确未升级的事项及理由：

BLOCKER / MAJOR 修复前不能 PASS。严重度本身不表示必须由用户解决。未运行的必需检查持续阻断且不可豁免。

### 覆盖与限制

- 事实正确性及证据与结论的语义匹配：
- 证据可追溯性：
- 适用范围和变体：
- 来源 / Profile 边界：
- 接口与关系正确性：
- 生命周期 / 错误路径完整性：
- 跨页一致性：
- 无依据 / 未知结论：
- 审核限制和未检查范围：

## 4. 汇总发现

| Finding ID | 阶段 | 严重度 | 文件 / Claim / Locator | 问题 | 必需修正 | 状态 |
|---|---|---|---|---|---|---|

## 5. 整体建议

- PASS：确定性 PASS，AI Review COMPLETED 且决策 PASS，无剩余 BLOCKER / MAJOR。
- FAIL：确定性检查有未解决必需违规，或 AI Review REVISE / REJECT。下述建议区分修复与终止。
- PARTIAL：用户明确要求仅确定性诊断，或没有硬性执行阻断但必需检查 / 声明范围未完整检查。
- BLOCKED：预期必需阶段未运行、结果无效，或必需前置条件阻止安全继续。

建议操作：PASS / REVISE / REJECT / NOT READY。REVISE 表示修正候选并重跑完整 Lint；REJECT 终止本 Change Set。PARTIAL 和 BLOCKED 均不能进入人工批准。

仅确定性报告或 AI Review NOT_RUN / INVALID 绝不等于整体 PASS。Lint 只读，不批准或发布候选。
