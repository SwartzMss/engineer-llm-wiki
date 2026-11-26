# Claim and Evidence Record Template

Use one Claim per independently verifiable statement. This template shows the minimum record shape; add conditional fields only when they apply. Omit inapplicable keys instead of writing null, empty arrays, or placeholders.

```yaml
claims:
  - claim_id: <stable-claim-id>
    statement: "<one atomic statement>"
    scope_type: process # system | repository | process | module | interface | workflow | profile | code_component
    scope_id: <stable-entity-id>
    status: verified # verified | inferred | unknown | stale | contradicted
    evidence_refs:
      - evidence_id: <evidence-id>
        relation: supports # supports | contradicts | qualifies
    # profile_ids: [qnx] # include only when the Claim is profile-specific
    # Required for inferred claims:
    # reasoning: "<explicit reasoning chain>"
    # assumptions: []
    # Add only when material:
    # limitations: "<scope / confidence limitation>"
    # last_verified_at: "<ISO-8601 timestamp>"

evidence:
  - evidence_id: <stable-evidence-id>
    repository_id: <manifest-repository-id>
    commit: <full-40-character-commit-sha>
    path: <repository-relative-path>
    locator_type: line_range # line_range | symbol | config_key | document_heading | artifact
    locator: "<exact source locator>"
    evidence_type: implementation # implementation | declaration | configuration | build_graph | static_analysis | documentation | test | history
    status: valid # valid | unverified | stale | inaccessible | conflicting | redacted
    # profile_ids: [qnx] # include only when the Evidence is profile-specific
    # Recommended after resolving the locator:
    # checked_at: "<ISO-8601 timestamp>"
    # Optional short excerpt; redact secrets and sensitive values:
    # excerpt: "<redacted excerpt>"
    # Optional analyzer provenance; include only when actually used:
    # analysis_snapshot_ref: "<candidate-relative snapshot path>"
    # analysis_method: "<analyzer method>"
    # parser_id: "<parser>"
    # parser_version: "<exact version>"
    # grammar_id: "<grammar>"
    # grammar_version: "<exact version>"
    # extractor_version: "<exact version>"
    # analysis_artifact_ref: "<artifact path + exact record locator>"
    # provider_id: "<external provider>"
    # provider_version: "<exact version>"
    # provider_artifact_ref: "<artifact path + exact record locator>"
```

## Conditional rules

- A non-Unknown Claim must have one or more Evidence references.
- An Unknown Claim may have no Evidence only when its missing evidence / unresolved question is stated.
- An inferred Claim must include reasoning; include assumptions when they affect the conclusion.
- Include `profile_ids` only for profile-specific Claims or Evidence. Do not emit empty arrays for platform-neutral records.
- Add analyzer provenance only when an analyzer actually supplied the observation. Keep the original source path and locator distinct from the derived artifact locator.
- Never invent values to fill the template.

## Review questions

- Is the statement atomic and scoped?
- Does every material claim link to evidence?
- Does the evidence prove the exact statement and relationship type?
- Is the commit pinned and locator resolvable?
- Is platform scope justified?
- Are inference, assumptions, limitations, and unknowns explicit?
