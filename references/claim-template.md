# Claim Record Template

Use one Claim per independently verifiable statement. This template defines the shared, source-neutral Claim envelope. Domain-specific details belong in the page or a justified Profile extension, not as mandatory fields on every Claim.

```yaml
claim_id: <stable-claim-id>
statement: "<one atomic statement>"
scope_type: source # source | page | or a justified Profile-defined scope
scope_id: <stable-source-or-scope-id>
status: verified # verified | inferred | unknown | stale | contradicted
evidence_refs:
  - evidence_id: <evidence-id>
    relation: supports # supports | contradicts | qualifies
# Required for inferred claims:
# reasoning: "<explicit reasoning chain>"
# assumptions: []
# Add only when material:
# limitations: "<scope / confidence limitation>"
# last_verified_at: "<ISO-8601 timestamp>"
```

## Rules

- A non-Unknown Claim must reference one or more Evidence records.
- An Unknown Claim may have no Evidence only when its missing evidence / unresolved question is stated.
- An inferred Claim must include reasoning; include assumptions when they affect the conclusion.
- `scope_type` is open: use `source`, `page`, or a justified Profile-defined scope. Existing Code Profile Claims using `repository` remain valid in both legacy and migrated workspaces; migration does not rename Claim scope values.
- Keep Claim IDs stable when wording is refined. Create a new ID only when the underlying fact or scope changes materially.
- Evidence records are defined separately in [Evidence Record Template](evidence-template.md).
