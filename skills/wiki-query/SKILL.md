---
name: wiki-query
description: 使用最小适用 Knowledge Profile 集合，基于已接受工程 Wiki 知识及有界来源检查回答工程问题。
---

# wiki-query

## 目标

优先使用已接受、已发布的 Wiki 知识回答工程问题；知识不足或用户明确要求验证时，进行有界只读来源检查。应用问题所需的最小 Profile 集合，保留来源溯源、不确定性、冲突和发布状态。

## 规范性引用

遵循：

- `docs/skill-contracts.md`
- `docs/knowledge-profiles.md`
- `docs/source-model.md`
- `docs/wiki-schema.md`
- `docs/question-driven-extraction.md`
- `docs/claim-evidence-model.md`
- `docs/state-machine.md`
- `docs/language-policy.md`
- `docs/wiki-maintenance.md`
- `docs/publication-recovery.md`

只从 `profiles/` 加载选定指导，不加载无关 Profile。

## 输入

- 用户问题及明确范围 / 比较约束。
- 已接受 Wiki 快照，以及相关的 `AGENTS.md`、`wiki/index.md`、Source Manifest、Page-Source Map、Claim、Evidence 和所属 Change Set / 报告。
- Wiki 证据不足或要求来源核验时，可选提供通过对应 Adapter 对精确固定来源版本的访问。
- 可访问 `docs/knowledge-profiles.md` 和 `profiles/`，以选择指导。

当前可执行 Adapter 为 Git 与 filesystem；源级核验遵循 docs/filesystem-source.md 或 Git 契约，不暗示能读取所有格式。

## Profile 选择

1. 理解知识目标：什么类型的答案才能解决问题？
2. 根据知识目标，通过 `docs/knowledge-profiles.md` 选择最小集合，不按来源类型、扩展名、页面路径或是否存在仓库选择。
3. 常见路由：
   - 软件行为观察、实现、模块职责、执行路径或代码原因：`code`。
   - 需求、预期行为、设计理由、约束、假设或验证意图：`spec-design`。
   - 跨设计意图、实现、测试或来源边界的重要比较：相关领域 Profile 加 `architecture-synthesis`。
4. `architecture-synthesis` 是附加综合视角，不是独立领域 Profile；至少需要关联两个不同来源边界或知识视角时使用。
5. 加载选定 Profile，验证 frontmatter 的 `profile_id` 完全匹配所选 ID。
6. 问题跨多个视角时，在关系获得证据前保持区分。不静默用代码推理替代规范 / 设计问题。
7. Profile 或来源能力不可用时，只回答受支持部分并说明精确限制。仅当知识目标存在实质歧义时，提出一个聚焦澄清问题。

Profile ID 属于查询执行范围，不是 Page、Claim、Evidence、Manifest 或 Map 的新增字段。原 Analysis Plan 或 Update Report 中的 ID 可作为溯源上下文，不要求新 Schema 字段。历史归属不可得时不得虚构；选择当前问题需要的视角并披露实质归属缺口。

## 前置条件与信任策略

- 要求 Manifest v4、Map v2，依赖已有 Evidence 前验证每条为 schema v2。空集合有效。必需产物缺失、版本不支持或记录不匹配均为 INVALID；指出问题，不猜测、修复、迁移或回退。
- 默认只查询 `content_status: accepted` 且所属 Change Set 为 `published` 的页面。
- 部分替换不使整批 Change Set 变为 superseded；未改页面保留原 owner 和回执。按选定 Wiki 快照解析归属，不按影响同批其他页面的最新变更判断。
- draft、pending、rejected、superseded、stale 和 contradicted Claim 不得作为未加限定的事实回答。
- verified Claim 不能证明页面或变更已批准 / 发布；分别检查页面、Change Set 和发布状态。
- 对每个使用的已发布变更，根据 `docs/publication-recovery.md` 验证完整回执、绑定及已观察到的最终提交。accepted / published 标签不能绕过缺失、不完整或损坏回执。
- 明确请求候选或历史知识时，标明状态、所属 Change Set 和版本，不作为已接受知识呈现。
- 仅问题需要多个字段、结构化比较或关系追踪时推导任务级约定，不为一次性查询增加全局字段。

## 步骤

### 1. 确定已接受 Wiki 快照

1. 在选定快照读取目标 `AGENTS.md` 和 `wiki/index.md`。
2. 用索引导航；索引缺失或不完整时进行有界页面发现并披露缺口，不在 Query 中修复文件。
3. 验证规范 Manifest、Map、Evidence 以及相关 Claim / Change Set / 报告。
4. 解析相关页面的所属 Change Set 和发布状态；暴露对应新知识前验证发布回执。
5. 不从标题、文件名、路径、目录或索引摘要推断批准、发布或 Profile 身份。

### 2. 选择并加载 Profile

1. 按上述路由选择问题所需最小集合。
2. 只加载选定文档并验证 ID。
3. 根据索引、实际内容、证据和所属变更记录定位相关已接受页面与 Claim。
4. 可用时使用原 Plan / Update Report 作为 Profile 溯源；路径或页面类型只是导航提示，不能证明 Profile。
5. 知识包含多个视角时保留各自 Claim 和证据。仅问题需要重要跨视角关系时增加 `architecture-synthesis`。

### 3. 检索与评估 Wiki 证据

1. 读取最小相关已发布页面、Claim、Evidence 和 Map 条目。
2. 检查 Claim / Evidence 状态、来源与版本有效性、页面状态、所属 Change Set 及回执。
3. 检查 Evidence 是否仍指向精确来源版本，以及更新的 selected 版本是否使知识可能过期。
4. 区分有依据事实、带明确推理的推断、未知与缺失证据、过期或不可访问证据，以及 Claim / 来源间的矛盾。
5. 不将索引摘要、Wiki 正文或先前聊天答案当作原始来源证据。

### 4. 判断是否需要来源检查

1. 已接受证据充分支持范围且用户未要求重新核验时，直接据此回答。
2. 证据不足、过期、有歧义或用户要求验证时，通过 Adapter 解析相关来源的精确不可变 Revision ID。
3. 确认 Adapter 能在该精确版本重开所需 Locator；可变分支、标签、路径、文件名、标题或 URL 都不是不可变版本。
4. 按 Profile 和问题只读最小必要来源单元。可做有界搜索 / 发现，再读原文；搜索结果只是导航。
5. 保留 Locator、Source ID、Revision ID 和抽取溯源。无法重开或访问时报告限制，不替换成相邻单元或当前版本。
6. 使用对应 Git 或 filesystem Adapter；依赖无法重开的历史版本或不可读资料时指出限制，只回答受支持部分，不改写 Wiki。

### 5. 仅在需要时综合

1. 先独立建立各领域视角证据，再关联。
2. 需求、设计理由、实现观察和测试结果保持独立 Claim。
3. 陈述要评估的精确关系、方向、适用范围及双方证据。
4. `architecture-synthesis` 只用于重要跨来源 / 跨 Profile 推理，不从相似名称、图示或结构推断符合性。
5. 来源冲突时披露，不在缺少明确人工决策或已记录优先级时选择权威。

### 6. 回答并保持只读

1. 按请求层次直接回答，不扩展到无关问题。
2. 引用相关页面 / Claim；重要事实还需原始 Source ID、不可变 Revision ID 和 Locator。
3. Git 来源在可用时包含仓库、完整 SHA、路径 / 行号 / 符号 / 配置定位；filesystem 来源包含 Source ID、清单 Revision 和可复核文件 Locator。
4. 说明答案是否依赖已接受 Evidence、本次是否重开来源，以及剩余未知和未检查范围。
5. Query 保持只读，包括 Wiki 文件和操作日志。只读来源检查不授权 Wiki 写入。
6. 仅明确请求或 Wiki 本地 `query_logging` 策略授权时追加脱敏查询事件。严格只读请求优先。日志策略不授权 Page / Claim / Evidence 修改、提交或发布。
7. 用户明确要求保存 / 记录 / 更新发现时，只把获授权写回路由到 `skills/wiki-update/SKILL.md` 的 Query Capture。普通问题不授权写入；capture 是经过常规门禁的独立候选，不使本答案直接成为已接受知识。

## 输出格式

- 直接答案。
- 选定 Profile ID 及理由。
- 相关已接受页面 / Claim 及实际发布状态。
- Source ID / 不可变 Revision ID / Locator。
- 本次是否重开来源单元。
- 已验证事实、推断、未知、过期证据、冲突和未检查范围。
- 仅实际持久化时提供查询事件引用；被要求但未保存时明确未保存状态。
- 明确请求 Query Capture 时给出候选 Change ID、影响页面和实际门禁状态，与直接答案区分。

不得把 Wiki 摘要引用为原始来源，保留底层溯源。
