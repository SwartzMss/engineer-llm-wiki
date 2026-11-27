# Process Inventory and Wiki Coverage Completeness

## 1. Purpose

The Source Manifest is the authoritative Process inventory and delivery-disposition record. LINT-015 performs the reverse completeness check: enumerate Manifest Processes first, then verify that each in-scope Process has a canonical page or an explicitly authorized omission.

Referential integrity and delivery completeness are different. Valid links among existing pages do not prove that every declared Process has been delivered. Completeness is measured against the declared Manifest; it cannot prove that an undiscovered Process is absent. Init must disclose inaccessible or uninspected repositories, and an incomplete inventory cannot receive manifest-wide PASS.

## 2. Manifest schema and dispositions

Schema version 2 requires a root `process_inventory` record and one `wiki_coverage` object per Process:

```yaml
process_inventory:
  discovery_status: partial # complete | partial | blocked
  inspected_repository_ids: []
  uninspected_repository_ids: []
  limitations: []

processes:
  - id: <process-id>
    wiki_coverage:
      status: pending # pending | documented | intentionally_omitted | deferred
      page_id: null
      page_path: null
      reason: null
      decision_ref: null
      follow_up_task_id: null
```

| Status | Required data | Resolved? | Meaning |
|---|---|---:|---|
| `pending` | No page / decision / task refs | No | Declared, not yet delivered |
| `documented` | `page_id`, `page_path` | Yes | Canonical Process overview exists and is mapped |
| `intentionally_omitted` | `reason`, resolvable `decision_ref` | Yes, with human approval | Authorized omission of this Process |
| `deferred` | `reason`, `follow_up_task_id` | No | Tracked gap; still incomplete |

Unused fields must be null. Do not retain stale page references after changing a Process to omitted or deferred.

The disposition is independent of Process lifecycle, Repository-to-Process mapping, Process-to-Profile support, page content status, and Change Set status. Task status is workflow metadata and never sets `wiki_coverage` automatically.

### Documented Process

A documented Process points to exactly one canonical overview page that exists, declares `type: process` and the same `process_id`, has the matching page ID, and has exactly one matching Page-Source Map entry with source references for the inspected implementing repositories. The page must be candidate or accepted, not stale or superseded.

### Intentionally omitted Process

An omission requires an immutable Process Omission Decision approved by an authorized human. It must name exactly one Process, a non-empty reason, the Manifest identity/schema version, and relevant implementing-repository commits. An empty search result, unknown mapping, lifecycle label, or AI assertion is not approval. See `references/process-omission-decision-template.md`.

### Deferred Process

A deferred Process requires a non-empty reason and a `follow_up_task_id` that resolves to a task in a retained Analysis Plan. If the task is part of the current run, it must appear in the current Plan; a prior deferred task may resolve through its retained earlier Plan. Deferred remains incomplete.

## 3. Coverage scope

The Change Set is the single source of truth for `process_coverage_scope`:

```yaml
process_coverage_scope:
  mode: selected_processes # full_manifest | selected_processes
  process_ids: [telemetry]
  out_of_scope_reason: "This change is limited to the telemetry Process."
```

- `full_manifest`: every Manifest Process is in scope; `process_ids` is empty and `out_of_scope_reason` is null.
- `selected_processes`: IDs are non-empty, unique, and resolve to Manifest entries; `out_of_scope_reason` explains why other entries are excluded.
- Null scope is allowed only when the change does not affect Process inventory/pages and is not an Init, Ingest, or Integrate run.
- The Analysis Plan contains tasks only for work in the declared scope. It does not repeat the full Manifest inventory or copy the Change Set scope.

A selected-processes run can pass for selected IDs while the manifest-wide result remains PARTIAL. Never describe selected-scope PASS as whole-System completeness.

## 4. Ingest responsibilities

1. Read the Manifest first and use the Change Set to determine the in-scope Process set.
2. Create tasks only for work that must be performed: normally one baseline task per Process planned for documentation; a deferred Process must reference a real follow-up task in the Analysis Plan.
3. Keep omission requests separate from approved omissions. Only a resolvable human decision permits `intentionally_omitted`.
4. Update `wiki_coverage` to `documented` only after the canonical Process page and Page-Source Map entry both exist and agree.
5. Do not create a task or page for every possible engineering topic. Process delivery completeness is not topic completeness.

## 5. LINT-015 validation

Run LINT-015 whenever the Source Manifest or a Process page changes, or when the run is Init / Ingest / Integrate. Lint computes coverage directly from the Manifest, Change Set scope, Process pages, omission decisions, Page-Source Map, and source-inventory record; it consults current or retained Analysis Plans only to validate task references. No separate Process Coverage Report is generated.

LINT-015 MUST:

1. Require Manifest schema version 2, a valid root `process_inventory`, and `wiki_coverage` on every Process entry. Legacy version 1 requires explicit migration.
2. Read scope only from the Change Set. For selected scope, verify every selected ID resolves and the out-of-scope reason is non-empty. Do not infer scope from generated pages.
3. If an Analysis Plan exists, validate its task registry: task IDs are unique, every task Process ID resolves to the Manifest and is in scope, repository IDs/commits match the Manifest, and each task has one valid status. An Analysis Plan is required for Ingest, but not for an Update that creates no new analysis task. Then enumerate Manifest Processes before reading pages and validate every in-scope disposition.
4. For `documented`, validate the canonical page, Process ID, page ID/path, content status, source revisions, and exactly one matching Page-Source Map entry.
5. For `intentionally_omitted`, resolve the human decision and verify Process ID, Manifest identity/schema version, reason, and relevant source revisions.
6. For `deferred`, verify the reason and that `follow_up_task_id` resolves in a retained Analysis Plan (current or prior). It remains incomplete and fails selected-scope completeness.
7. Treat `pending` or missing/invalid dispositions as incomplete. Unresolved implementing-repository mappings must be reported and cannot be silently treated as complete.
8. Reverse-check Process pages: every page must resolve to a Manifest Process and match its declared page ID/path. Orphan, duplicate, or unregistered Process pages fail.
9. Report every Manifest Process exactly once in the LINT-015 section of the Lint Report, including out-of-scope entries, with selected-scope and manifest-wide results.
10. For manifest-wide PASS, require complete discovery, valid dispositions for every Manifest Process, the superproject and every Manifest repository inspected exactly once at pinned revisions, no uninspected repositories, and no unresolved discovery limitations. A selected-scope run may report manifest-wide PASS only when all out-of-scope entries are already validly resolved.

LINT-015 ties together existing manifest, Page-Source Map, and index checks; it does not replace them.

## 6. Result semantics

- **Selected-scope PASS:** every selected Process is documented or explicitly approved as intentionally omitted, and all required references resolve.
- **Selected-scope FAIL:** any selected Process is pending/deferred, has an invalid disposition, lacks its page/map, or lacks omission approval.
- **Selected-scope PARTIAL:** required source inventory or validation capability is unavailable.
- **Manifest-wide PASS:** requires complete source discovery and valid dispositions for every Manifest Process, including out-of-scope entries. A selected-scope PASS alone does not imply it.
- **Manifest-wide PARTIAL:** any Manifest Process is pending/deferred or has an invalid disposition, or source discovery is incomplete. An out-of-scope Process that already has a valid disposition does not by itself make the manifest-wide result partial.

The LINT-015 section in `references/lint-report-template.md` is the sole coverage report. A selected-scope PASS does not imply manifest-wide PASS.

## 7. Legacy migration

Before Process Coverage Lint can PASS on a schema-version-1 Manifest:

- set `schema_version: 2`;
- add `process_inventory` with honest discovery status and inspected/uninspected repository lists;
- add `wiki_coverage` to every Process;
- point documented entries to an existing canonical Process page and matching Page-Source Map entry;
- use intentionally_omitted only with an explicit human decision;
- leave unresolved entries pending or deferred.

Never mass-fill Processes as documented or omitted by assumption. Recompute the Source Manifest digest and refresh any candidate binding/approval that depends on it.
