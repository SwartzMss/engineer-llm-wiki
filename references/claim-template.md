# Claim 记录模板

每个可独立验证的陈述使用一个 Claim。本模板定义共享、来源无关的 Claim 结构。领域细节放在页面或有依据的 Profile 扩展中，不作为每条 Claim 的强制字段。

```yaml
claim_id: <stable-claim-id>
statement: "<one atomic statement>"
scope_type: source # source | page | 或有依据的 Profile 范围
scope_id: <stable-source-or-scope-id>
status: verified # verified | inferred | unknown | stale | contradicted
evidence_refs:
  - evidence_id: <evidence-id>
    relation: supports # supports | contradicts | qualifies
# inferred Claim 必需：
# reasoning: "<explicit reasoning chain>"
# assumptions: []
# 仅在影响结论时加入：
# limitations: "<scope / confidence limitation>"
# last_verified_at: "<ISO-8601 timestamp>"
```

## 规则

- 非 unknown Claim 必须引用至少一个 Evidence。
- unknown Claim 仅在说明缺失证据 / 未解决问题时才可没有 Evidence。
- inferred Claim 必须包含 reasoning；影响结论时还需 assumptions。
- `scope_type` 开放，可用 `source`、`page` 或有依据的 Profile 范围。Code Profile 可在有意义时使用 `repository`，不改变共享来源溯源字段。
- 仅细化措辞时保持 Claim ID 稳定；底层事实或范围实质改变才新建 ID。
- Evidence 独立定义于[证据记录模板](evidence-template.md)。
