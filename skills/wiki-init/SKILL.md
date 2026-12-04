---
name: wiki-init
description: 初始化 Git 或普通文件 / 目录来源和目标 Wiki，记录来源身份、精确版本、适用指令及轻量导航提示。
---

# wiki-init

## 目标

准备安全、可复现的来源快照和空白或现有 Wiki 工作区。Init 是轻量准备，不是实质性来源理解阶段。

## 规范性引用

遵循 docs/skill-contracts.md、docs/wiki-schema.md、docs/claim-evidence-model.md、docs/state-machine.md、docs/failure-handling.md、docs/language-policy.md 和 docs/wiki-maintenance.md。使用 references/source-manifest-template.md、references/page-source-map-template.md 和 references/init-report-template.md。

## 输入

必需：
- 获授权且宿主可访问的来源文件、目录或 Git 仓库；无需用户提供 Adapter 或 Git commit（普通文件来源）。
- 目标 Wiki 工作区；候选冻结 / 发布仍遵循现有 Wiki Git 快照契约。
- 读取来源和写入指定 Wiki 工作区的权限。

可选：
- 来源展示名称或规范引用。
- 其他来源文件、目录、仓库或 submodule。
- 重新初始化时的现有 Source Manifest 和 Wiki 清单。

## 前置条件

- 确认来源和 Wiki 工作区是不同且获授权的位置。
- 写入前检查目标 Wiki 状态；Git 来源检查相关 Git 状态，普通文件来源不需要 Git。不覆盖用户未提交变更。
- 已有 Manifest 时保留并比较，不得静默替换。
- 任何写入前，按规范契约验证全部已有带 Schema 的产物：Manifest v1、Evidence v1、Page-Source Map v1。Init 负责创建的产物可以缺失；不得伪造 Evidence 或占位映射。已有产物格式错误或使用其他版本时，停止且不修改，并报告问题。不支持旧版模式或迁移。
- 确认要检查的来源版本。

## 步骤

1. 按实际来源选择 Adapter：Git 来源记录稳定 Source ID、完整 commit SHA、分支和状态；普通文件 / 目录按 docs/filesystem-source.md 登记稳定 Source ID、授权范围及 SHA-256 文件清单 Revision。禁止为普通来源执行 git init。
2. 读取授权范围内根目录及适用上级目录的 AGENTS.md；普通来源不存在该文件时正常记录，不为此扩大授权范围。
3. 仅对 Git 来源发现相关 submodule，在 Git Adapter 元数据中记录预期固定 SHA、实际检出 SHA 和状态。独立分析的 submodule 注册为独立 Source；不影响范围的 submodule 不要求记录。
4. 记录相关嵌套 AGENTS.md，并在分析对应范围前读取。
5. 记录不可访问、未初始化、权限拒绝和版本不匹配的位置。
6. 新工作区创建 schema_version 为 1 的 Source Manifest，包含 Source ID、实际 Adapter 身份、不可变 Revision ID、访问状态及 Adapter 元数据。已有 Manifest v1 工作区保留历史版本，不再属于范围的原 selected 版本标为 historical，仅更新实际检查的 Source 条目。拒绝其他 Schema 版本，不迁移或重新解释。
7. 在 Initialization Report 记录绑定精确版本的精简 Source Discovery Snapshot。对应 Adapter 只记录有导航价值的潜在入口、主要构建 / 配置文件、公开接口、维护中的文档和测试。Init 不创建行为结论。
8. 创建或更新 Wiki 骨架和索引，只使用 Page-Source Map v1。缺失时初始化，已有有效映射则保留；其他版本停止处理，不重写或迁移。只索引已有页面，不为每个目录、模块或符号创建空页面。
9. 创建或更新目标根目录 AGENTS.md 的维护章节，保留人工指令并记录包定位及版本。
10. 仅在缺失时初始化 wiki/log.md，绝不替换已有历史。在获授权工作区记录实际观察到的 init 事件。

## 输出

- 使用唯一规范契约的 Source Manifest v1 和 Page-Source Map v1。
- 绑定精确版本和 Adapter 访问 / 检出状态的 Source Discovery Snapshot。
- Wiki 骨架、索引、目标 AGENTS.md 和只追加日志。
- 包含范围、跳过 / 不可访问路径、限制和待解决问题的 Initialization Report。

## 验收检查

- 范围内 Git Source 使用完整 commit SHA；filesystem Source 使用真实的 SHA-256 清单 Revision，访问 / 范围 / 版本状态真实。
- 适用时比较 submodule 预期和实际 commit。
- 读取适用 AGENTS.md，或明确标记不可访问 / 未找到。
- 发现提示精简、有用并绑定已检查版本，不作为实现证据。
- 不要求领域专属架构、平台、进程或关系清单。
- Init 不创建缺少依据的架构 Claim。
- 不向 Wiki 复制秘密。
- 保留已有 Wiki 历史、人工指令和已接受知识。

## 失败处理

安全时继续独立来源范围。范围内来源不可访问或被跳过时返回 PARTIAL；来源快照不安全或不一致时返回 BLOCKED。来源清单不完整时不得报告 PASS。

## 安全

不修改源码、submodule 固定版本、仓库配置或 Git 远端。不删除或替换已有 Wiki 历史。未经明确授权，不提交、推送、创建 PR 或合并。
