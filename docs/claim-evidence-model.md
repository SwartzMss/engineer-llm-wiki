> **Scope:** This document defines the shared Claim / Evidence / Page-Source Map contract. New records use Evidence v2 and Page-Source Map v2. Complete legacy v3 / unversioned legacy Evidence / Map-v1 workspaces remain supported until explicit migration.

# Claim, Evidence, and Page-Source Mapping

## 1. Purpose

This document defines the traceability model connecting a human-readable Wiki statement to the exact source revision and locator that supports it. A page-level bibliography alone is insufficient: material claims MUST map to specific evidence records.

## 2. Canonical storage

For the current Wiki layout, store:
- Source Manifest at `wiki/_meta/source-manifest.yaml`;
- each Claim at `wiki/_meta/claims/<claim-id>.yaml`;
- each Evidence record at `wiki/_meta/evidence/<evidence-id>.yaml`;
- Page-Source Map at `wiki/_meta/page-source-map.yaml`;
- Change Set and run reports under `wiki/_meta/changes/<change-id>/`.

Human-readable Wiki pages reference stable Claim IDs in frontmatter or inline metadata. Do not duplicate the full Claim/Evidence record into multiple pages; link to the canonical record.

For approval binding, compute `source_manifest_digest` as SHA-256 over the exact UTF-8 bytes (LF line endings) of the committed `wiki/_meta/source-manifest.yaml`. Compute `diff_digest` as SHA-256 over the exact output bytes of `git diff --binary --no-ext-diff --no-renames <base_wiki_commit> <candidate_wiki_commit>`. Store both digests in the Change Set and Human Decision record; do not embed a self-referential digest inside the manifest.

For uncommitted candidates and external binding storage, follow docs/human-review.md section 4. Include new/deleted files through a temporary Git index and keep the resulting patch digest outside its own preimage. The frozen Change Set may reference an immutable external binding record instead of embedding its own commit/digest; reports and decisions use the resolved values.

## 3. Claim

A Claim is one atomic, reviewable statement. Split a paragraph when it contains independently verifiable facts. The Claim envelope is intentionally small; task-specific domain attributes belong in the page or a justified extension, not as mandatory fields on every Claim.

Minimum required fields:

| Field | Required | Meaning |
|---|---|---|
| `claim_id` | yes | Stable ID, unique within the Wiki |
| `statement` | yes | One atomic factual statement, in Simplified Chinese by default |
| `scope_type` | yes | Stable scope kind, normally `source` or `page`; existing Profile-defined values such as `repository` remain valid |
| `scope_id` | yes | Stable ID of the scoped entity |
| `status` | yes | Claim status from docs/state-machine.md |
| `evidence_refs` | yes | Evidence IDs with `supports` / `contradicts` / `qualifies`; empty only for an explicitly Unknown claim with a gap description |

Conditional / recommended fields:

| Field | When to include | Meaning |
|---|---|---|
| `reasoning` | Required when status is `inferred` | Explicit reasoning chain |
| `assumptions` | When an inference depends on assumptions | Assumptions that could change the conclusion |
| `limitations` | When evidence is partial, indirect, or bounded | Scope and confidence limits |
| `last_verified_at` | Recommended after evidence validation | Timestamp of the most recent validation |

Claim IDs MUST remain stable when wording is refined. Create a new ID when the underlying fact or scope changes materially.

## 4. Evidence record

Core and conditional fields:

| Field | Required | Meaning |
|---|---|---|
| `evidence_id` | yes | Stable evidence identifier |
| `schema_version` | yes | Exactly `2` |
| `source_id` | yes | Source ID from Source Manifest |
| `revision_id` | yes | Immutable Revision ID belonging to that Source |
| `locator.type` | yes | Adapter-defined locator type |
| `locator.value` | yes | Adapter-defined source-native locator payload |
| `evidence_type` | yes | Meaningful evidence category; examples include implementation, declaration, configuration, static_analysis, documentation, test, and history. The value is extensible, not a global enum. |
| `status` | yes | Evidence status from docs/state-machine.md |
| `checked_at` | recommended | When the locator was last resolved |
| `excerpt` | optional | Short supporting excerpt; omit or redact sensitive content |

An evidence-to-claim link MUST also state its role: `supports`, `contradicts`, or `qualifies`.

### Optional derived-tool provenance

When an Evidence record relies on an external analyzer or generated analysis artifact, retain the original Source ID, Revision ID, and locator, and add only the provenance needed to reproduce the derived observation:

- `analysis_tool`: tool or provider name;
- `analysis_tool_version`: exact version or revision, when available;
- `analysis_artifact_ref`: artifact path plus exact record locator;
- `analysis_configuration`: relevant configuration or digest, only when it affects the result.

Derived artifacts supplement source evidence; they do not replace it. Verify material findings against the original source before treating them as facts.

## 5. Claim-to-evidence rules

- The evidence must support the exact wording, not merely the general topic.
- Behavior claims should prefer implementation, configuration, and tests over comments or README text.
- A declaration proves that an interface is declared, not that it is invoked at runtime.
- Runtime interactions, communication paths, and execution-order claims need evidence appropriate to those relationships.
- A claim limited to a build, runtime, or deployment variant must state that exact scope and cite evidence inspected for that variant.
- Do not generalize a finding across variants that were not inspected.
- Negative claims require a bounded search scope and method. Prefer a bounded statement that names the inspected Source and Revision over a system-wide assertion.
- Inferred claims must expose the reasoning chain and assumptions.
- External-analyzer evidence must identify the provider and exact version, Source ID / Revision ID, analyzed scope, artifact locator, and known resolution limitations. Do not treat unresolved or heuristic matches as verified edges.
- A Mermaid diagram passing syntax validation is not semantic evidence; every material edge must map to source-backed relationship Claims / Evidence.
- Unknown claims must identify the missing evidence or unresolved question.
- Do not copy secrets, tokens, private keys, personal data, or sensitive payloads into evidence excerpts. Preserve the locator and mark the evidence redacted where necessary.

## 6. Optional entity scope

Claims normally use `scope_type: source` or `scope_type: page`; existing Code Profile Claims using `repository` remain valid in legacy and migrated workspaces and do not need to be renamed. Use another scope type only when a corresponding optional Profile-defined entity page/record exists and improves traceability. Do not create cross-entity mapping records by default.

If configuration or runtime variants matter to a finding, state the exact variant in the Claim statement or its limitations and cite evidence inspected for that variant. Do not create a global variant taxonomy merely to store a one-off distinction.

## 7. Page-source map

The Page-Source Map is the reverse index used by incremental update. It maps each Wiki page to the Claims it contains and the exact Source / Revision pairs and source-native dependencies it relies on.

Required fields per substantive page:

- `page_id`, `path`, `page_type`, and `content_status`;
- `claim_ids` for the material Claims on that page;
- `source_refs` containing `source_id`, `revision_id`, and relevant Evidence IDs; optional `dependency_locators` add inspected dependencies not already represented by Evidence.

Conditional / optional fields:

- `depends_on_pages` only when downstream page dependencies are known;
- `last_reviewed_change_id`, `last_reviewed_wiki_commit`, and `last_reviewed_at` when review metadata is available.

A Page-Source Map entry MUST be updated only after its page and cited sources have actually been inspected. Do not create placeholder references or infer dependencies. It is not enough to update all Source revisions globally.

## 8. Incremental invalidation

When a source changes:

1. Ask the responsible Adapter to compare the old and new immutable revisions.
2. Obtain changed source-native locators or an explicit unknown-impact result.
3. Find Evidence and Page-Source Map dependencies affected by those locators.
4. Mark affected evidence stale and affected claims stale until revalidated.
5. Traverse Page-Source Map dependencies to identify all affected dependent pages.
6. Reinspect the changed source and surrounding context.
7. Revalidate both ends of affected interfaces and relationships where possible.
8. Update only affected pages; preserve unrelated human edits.
9. Rerun the complete Lint Skill, including deterministic checks and its AI Review phase, for the impact scope.
10. Require a new human decision for the new candidate snapshot.

If changed paths cannot be mapped reliably, mark the impact scope unknown and broaden review conservatively.

## 9. Compatibility

- A v4 workspace uses Manifest v4, Evidence v2, and Page-Source Map v2 together.
- A legacy workspace uses Manifest v3, the legacy Evidence shape, and Page-Source Map v1 together.
- Do not silently mix the two generations. Existing legacy records remain valid until explicit migration under [Source Model Migration](source-model-migration.md).
- Evidence IDs and Claim IDs remain stable across migration; the source / revision / locator envelope changes, not the underlying knowledge statement.

## 10. Example

```yaml
claims:
  - claim_id: repo.sample.startup.001
    statement: "该仓库通过配置文件注册指定的服务入口。"
    scope_type: source
    scope_id: sample-repo
    status: verified
    evidence_refs:
      - evidence_id: ev.sample.config.001
        relation: supports
    limitations: "仅适用于记录的 source revision。"

evidence:
  - evidence_id: ev.sample.config.001
    schema_version: 2
    source_id: sample-repo
    revision_id: "<40-character-full-commit-sha>"
    locator:
      type: git.line_range
      value:
        path: "config/service.yaml"
        range: "12-24"
    evidence_type: configuration
    status: valid
    checked_at: "YYYY-MM-DDThh:mm:ssZ"
```

The values above are illustrative placeholders, not claims about a real project.
