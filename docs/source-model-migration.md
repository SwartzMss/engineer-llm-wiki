# Source Model Migration: Legacy v3 to v4

## 1. Purpose and safety

This procedure migrates an existing repository-oriented Wiki workspace to the source-neutral storage contract:

- Source Manifest v3 -> v4.
- Legacy Evidence records -> Evidence v2.
- Page-Source Map v1 -> v2.

Migration is explicit and candidate-based. It is not part of ordinary Init, Ingest, Query, Update, or Lint. Do not rewrite accepted records in place before the migration candidate is reviewed.

The migration changes provenance representation, not knowledge meaning. It must preserve Source identity, revision identity, Claim IDs, Evidence IDs, page IDs, accepted history, and human edits.

## 2. Preconditions

Before starting:

1. Read the exact accepted Wiki base and current Source Manifest, Evidence records, Page-Source Map, and Change Sets.
2. Confirm the Wiki working tree has no unrelated uncommitted edits.
3. Record the old Manifest digest and the counts of Claims, Evidence records, pages, and source references.
4. Confirm every legacy `repositories[].id` is unique; every Evidence / Page-Source Map `repository_id` resolves to exactly one `repositories[].id`; and every referenced commit is a full SHA.
5. Confirm every Evidence and Page-Source Map reference resolves. Missing or ambiguous references make migration BLOCKED until reconciled.
6. Create a new migration Change Set and candidate branch/worktree. Never mutate the accepted base.

## 3. Deterministic field mapping

### Source Manifest v3 -> v4

The legacy Manifest identifies repositories with `repositories[].id`; legacy Evidence and Page-Source Map records refer to that same identifier using `repository_id`. Validate this join before migration; do not expect a `repositories[].repository_id` field.

For every legacy `repositories[]` entry:

| Legacy field | v4 field |
|---|---|
| `id` | `sources[].id` (preserve exact value) |
| `name` | `sources[].name` |
| canonical `remote` | `sources[].reference` |
| `commit` | `sources[].revisions[].id` (preserve exact full SHA) |
| `branch` | `sources[].revisions[].display_ref` |
| actual source accessibility | `sources[].access_status` (`accessible`, `inaccessible`, or `unknown` based on observed access; do not infer it from branch name) |
| `path` | Git Adapter `adapter_metadata.workspace_path` |
| checkout state | Git Adapter `adapter_metadata.checkout_status` |
| `agents_files` | Git Adapter `adapter_metadata.agents_files` |
| `submodules` | Git Adapter `adapter_metadata.submodules` |

Set the migrated current commit revision to `status: selected`. For every additional full commit SHA referenced by legacy Evidence or Page-Source Map records, add a revision entry with the same ID and `status: historical`, unless it is also selected for the migration task. Do not invent revisions.

If a legacy submodule has its own repository ID and was independently used as a source, create a corresponding Git Source entry with that same ID. Preserve its parent pin, expected revision, observed revision, and checkout status in Git Adapter metadata. If the submodule was only recorded as a pin and was not independently analyzed, retain it as parent Adapter metadata; do not invent an independent source.

### Legacy Evidence -> Evidence v2

Preserve `evidence_id`, `evidence_type`, `status`, timestamps, excerpts, and derived-tool provenance.

| Legacy field | Evidence v2 field |
|---|---|
| `repository_id` | `source_id` (same value as migrated Source ID) |
| `commit` | `revision_id` (same full SHA) |
| `path` + `locator_type` + `locator` | `locator.type` + `locator.value` |

Convert the Git locator payload as follows:

| Legacy locator type | v2 locator type | v2 locator value |
|---|---|---|
| `line_range` | `git.line_range` | `{ path, range }` |
| `symbol` | `git.symbol` | `{ path, symbol }` |
| `config_key` | `git.config_key` | `{ path, key }` |
| `document_heading` | `git.document_heading` | `{ path, heading }` |
| `artifact` | `git.artifact` | `{ path, reference }` |

For a legacy locator type not listed above, preserve its exact type under `git.<legacy-type>` and preserve the old scalar locator as `value`, alongside `path`. Do not guess a more specific interpretation.

If the referenced historical commit or locator cannot be reopened, preserve the exact IDs and locator payload, set the revision / Evidence status to `inaccessible` or `unverified` as appropriate, and mark dependent Claims stale / unknown. Never leave unresolvable Evidence marked `valid`.

Example:

```yaml
schema_version: 2
evidence_id: ev.sample.config.001
source_id: sample-repo
revision_id: <full-commit-sha>
locator:
  type: git.line_range
  value:
    path: config/service.yaml
    range: "12-24"
evidence_type: configuration
status: valid
```

### Page-Source Map v1 -> v2

Preserve `page_id`, Wiki `path`, `page_type`, `content_status`, `claim_ids`, page dependencies, and review metadata.

For each legacy `source_refs[]` entry:

- `repository_id` -> `source_id`, preserving the ID.
- `commit` -> `revision_id`, preserving the full SHA.
- `evidence_ids` remain unchanged.
- Convert each legacy `paths[]` item to a Git Adapter dependency locator:
  `{ type: git.path, value: <repository-relative-path> }`.

Group entries by the exact Source ID + Revision ID pair. Do not merge different revisions. Deduplicate identical dependency locators and Evidence IDs without changing their identities.

### Change Sets and snapshot bindings

Update each active migration candidate's Source Manifest version and relevant source revision references to v4 names. Do not rewrite immutable historical Change Sets, Human Decisions, Lint Reports, or publication records. They remain valid historical records under the schema generation they originally bound.

The migration Change Set must bind the new Manifest digest, candidate Wiki diff, all transformed Evidence and Page-Source Map records, and the same source revisions as the legacy base.

## 4. Atomicity and failure behavior

- Transform Manifest, all affected Evidence records, and Page-Source Map in one candidate Change Set.
- Do not publish a partial migration.
- Do not mix v1 and v2 Evidence records or v1 and v2 Page-Source Map entries in the final v4 candidate.
- If any old source, revision, Evidence ID, locator, Claim reference, or page dependency cannot be mapped deterministically, stop and report BLOCKED or PARTIAL with the exact records affected.
- Preserve the legacy accepted base unchanged. A failed candidate may be discarded; do not attempt an in-place rollback over human edits.
- Re-run the complete Lint gate (deterministic checks + AI Review), then require human approval and explicit publication as for any other Wiki change.

## 5. Acceptance checks

A migration candidate is ready for Lint only when all of the following hold:

- Exactly one Source Manifest v4 is canonical.
- Every legacy repository ID has a matching Source ID with the same stable identifier.
- Every Evidence ID and Claim ID is preserved.
- Every Evidence v2 record references an existing Source ID and Revision ID record in the Manifest.
- Evidence marked `valid` resolves at the exact revision; inaccessible / unverified records carry explicit status and do not support verified Claims.
- Every locator payload preserves the old path and locator meaning exactly.
- Every Page-Source Map entry is v2 and references existing Evidence IDs with matching Source / Revision pairs.
- Every legacy path dependency is represented by a Git Adapter `dependency_locator`.
- All historical revisions referenced by accepted Evidence remain represented in the Manifest.
- No duplicate IDs, dangling references, fabricated revisions, credentials, or unsupported data transformations exist.
- Page content, accepted history, human edits, and previous approval records are unchanged except for the explicit migration diff.

Use [Source Model v4 Compatibility Validation](../tests/source-model-compatibility.md) for the storage-mode and migration conformance matrix. After publication, the workspace uses the v4 storage contract. Only then may a new Adapter be added to that workspace.
