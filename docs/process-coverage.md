# Process Inventory and Wiki Coverage Completeness

## 1. Purpose

The Source Manifest is not only a provenance index. It is also the declared Process inventory against which Wiki delivery must be checked.

The workflow has two different completeness questions:

1. **Referential integrity:** Do the pages, Claims, Evidence, IDs, links, and Page-Source Map entries that already exist refer to valid objects?
2. **Delivery completeness:** For every Process declared in the Manifest, is there a canonical Process page or an explicit, authorized disposition explaining why no page exists?

Passing referential integrity does not imply delivery completeness. LINT-015 performs the reverse check: enumerate Manifest Processes first, then verify each required page/disposition.

Completeness is measured relative to the declared Source Manifest. It cannot prove that an undiscovered Process is absent. Init must inspect the relevant source inventory, record candidate/unknown mappings, and disclose inaccessible or uninspected repositories. A partial source inventory cannot produce a manifest-wide PASS.

## 2. Manifest schema

Source Manifest schema version 2 requires an explicit Process-discovery record and a delivery disposition on every `processes[]` entry.

The root-level discovery record is:

```yaml
process_inventory:
  discovery_status: partial # complete | partial | blocked
  inspected_repository_ids: []
  uninspected_repository_ids: []
  limitations: []
```

The repository ID lists include the superproject repository ID plus every repository ID declared in the Manifest. A manifest-wide PASS requires all declared source repositories to be inspected at their pinned revisions, no uninspected IDs, and no unresolved discovery limitations.

Every Process entry also includes:

```yaml
wiki_coverage:
  status: pending # pending | documented | intentionally_omitted | deferred
  page_id: null
  page_path: null
  reason: null
  decision_ref: null
  follow_up_task_id: null
```

The coverage disposition is independent from:
- `lifecycle_status` (whether the real-world Process is active/candidate/retired);
- Repository-to-Process mapping status;
- Process-to-Profile support status;
- Analysis Task execution/`coverage_status`;
- page `content_status`;
- Change Set status and run outcome.

### Status semantics

| Status | Required data | Counts as resolved? | Rule |
|---|---|---:|---|
| `pending` | No page/decision/follow-up refs | No | Declared but not yet delivered |
| `documented` | `page_id`, `page_path` | Yes | Canonical Process overview exists and is mapped |
| `intentionally_omitted` | `reason`, resolvable `decision_ref` | Yes, with approval | Human decision explicitly approves omitting this Process |
| `deferred` | `reason`, `follow_up_task_id` | No | Known gap tracked for later work |

Unused fields must be null. Do not retain stale page references after changing a Process to omitted or deferred.

### Documented page contract

A `documented` Process must point to exactly one canonical primary overview page:
- the file exists at `page_path`;
- frontmatter declares `type: process` and the same `process_id`;
- the page ID equals `page_id`;
- page `content_status` is `candidate` or `accepted`, not stale/superseded/rejected;
- one matching Page-Source Map entry exists with `page_type: process`, the same page ID/path, and source references for the inspected implementing repositories;
- the page is indexed exactly once with its actual page/change state.

Supporting profile pages, Module pages, repository pages, and System pages do not substitute for the canonical Process overview.

### Intentionally omitted contract

An omission is an explicit human decision, not an AI inference. It requires:
- a non-empty reason;
- a resolvable `decision_ref` to an immutable Process Omission Decision record, normally stored at `wiki/_meta/decisions/process-omission/<decision-id>.yaml`;
- `decision: omit_from_wiki`, the same Process ID, a named human decision-maker, a timestamp, the Source Manifest ID/schema version, and the implementing repositories' pinned source revisions.

Use `references/process-omission-decision-template.md`. This decision authorizes omission of one Process only; it does not approve the current Change Set for publication. A prior Human Decision may be reused only when it explicitly contains the same Process ID, Manifest identity, and relevant pinned source revisions. The omission record must not hash the final Manifest bytes because the Manifest contains the record's own decision_ref, which would create a circular digest dependency.

An empty search result, uncertain Repository mapping, candidate lifecycle status, inaccessible source, or lack of time is not an omission decision. Those cases remain pending or deferred.

### Deferred contract

A deferred Process requires:
- a non-empty reason;
- a resolvable `follow_up_task_id` in the Analysis Plan / Task records.

Deferred means incomplete. It makes the selected-scope completeness result FAIL until the Process is documented or explicitly omitted by a human decision.

## 3. Coverage scope

The Change Set declares `process_coverage_scope`:

```yaml
process_coverage_scope:
  mode: selected_processes # full_manifest | selected_processes
  process_ids:
    - telemetry
  out_of_scope_reason: "This change is limited to the telemetry Process."
```

- **full_manifest:** every Process in the Source Manifest is in scope. `process_ids` must be empty and `out_of_scope_reason` null.
- **selected_processes:** `process_ids` must be non-empty, unique, and resolve to Manifest Process IDs. `out_of_scope_reason` must explain why remaining Process entries are not part of this run.
- Null scope is allowed only for a change that does not modify the Source Manifest's Process inventory or any Process page and is not an Init / Ingest / Integrate run.
- The Analysis Plan and Process Coverage Report must repeat the exact scope. Lint must not infer scope from the pages that happen to exist.

A selected-processes run can pass for the selected IDs while the manifest-wide result remains PARTIAL. It must not be described as whole-System or full-manifest completeness. Existing out-of-scope statuses are still reported; their absence from this run is not evidence of completion.

## 4. Ingest contract

Before deep source analysis:
1. Enumerate every Process in the Manifest and reconcile it against the declared Change Set scope.
2. Write every Manifest Process exactly once in the Analysis Plan inventory table, including out-of-scope entries.
3. Assign each in-scope Process a planned action: document, request an omission decision, or defer with a follow-up task.
4. A Process planned for documentation receives at least one bounded Analysis Task and a canonical overview path.
5. Do not update `wiki_coverage` to `documented` until the page and Page-Source Map entry both exist and agree.
6. Do not update it to `intentionally_omitted` until the Process Omission Decision record exists and explicitly approves the omission.
7. Keep unresolved entries pending; keep deferred entries linked to a real follow-up task.

Analysis Task `coverage_status: complete` means only that the individual task met its acceptance criteria. It never sets Process `wiki_coverage.status` automatically.

## 5. LINT-015 validation algorithm

When Process inventory/pages are in scope, LINT-015 MUST:

1. Require Source Manifest schema version 2 and a `wiki_coverage` object on every Process entry. A legacy version-1 manifest must be migrated explicitly; missing coverage is never interpreted as intentionally omitted.
2. Read `process_coverage_scope` from the Change Set and verify the Analysis Plan and Process Coverage Report use the same scope.
3. Enumerate Manifest Process entries first. Validate stable unique Process IDs and legal status values.
4. For each in-scope Process:
   - `documented`: verify the primary page contract, Page-Source Map binding, current source revisions, and index registration;
   - `intentionally_omitted`: verify reason and the approving Process Omission Decision record / prior Human Decision, including Process ID, Manifest ID/schema version, and relevant pinned source revisions;
   - `pending` or `deferred`: FAIL the selected-scope completeness check;
   - missing/invalid disposition or unresolved implementing-repository mapping: FAIL or PARTIAL with an exact finding; never silently pass.
5. Reverse-enumerate current Process pages. Every page must resolve to a Manifest Process and agree with its declared page ID/path. Orphan, duplicate, or unregistered Process pages are FAIL.
6. Produce counts for every Manifest Process, including out-of-scope entries, and state selected-scope and manifest-wide results separately.
7. For full-manifest PASS, verify process_inventory.discovery_status is complete, inspected_repository_ids covers the superproject plus every Manifest repository exactly once, uninspected_repository_ids is empty, and limitations contain no unresolved discovery gaps. Also verify every source checkout matches its pinned revision. Inaccessible, uninitialized, mismatched, or uninspected repositories prevent a manifest-wide PASS.

LINT-015 does not replace LINT-003 (source manifest / pinned commits), LINT-006 (Page-Source Map), or LINT-012 (index coverage). It binds those existing checks to each required Process entry.

## 6. Result semantics

- **Selected-scope PASS:** every selected Process is documented or explicitly approved as intentionally omitted; all required references resolve.
- **Selected-scope FAIL:** any selected Process is pending/deferred, has an invalid disposition, lacks its page/map, or lacks an omission approval.
- **Selected-scope PARTIAL:** required source inventory or validation capability is unavailable, so completeness cannot be established.
- **Manifest-wide PASS:** only possible when full_manifest scope is checked, process_inventory.discovery_status is complete, every declared source repository was inspected at its pinned revision, no discovery limitations remain, and all Manifest Processes have valid resolved dispositions.
- **Manifest-wide PARTIAL:** any Process is out of scope, pending/deferred, or source discovery is incomplete.

A LINT-015 PASS for selected scope does not imply manifest-wide PASS. The Process Coverage Report must show both values and exact counts.

## 7. Legacy migration

Schema-version-1 manifests remain readable for historical provenance. Before a Process Coverage Lint can PASS:
- set `schema_version: 2`;
- add `process_inventory` with an honest discovery status and inspected/uninspected repository lists;
- add `wiki_coverage` to every Process;
- point documented entries to an existing canonical Process page and matching Page-Source Map record;
- use intentionally_omitted only with an explicit approving Process Omission Decision;
- leave unknown/unresolved entries pending or deferred.

Never mass-fill all existing Processes as documented based only on page counts, or as omitted to make the gate pass. Recompute the Source Manifest digest and refresh any candidate binding/approval that depends on it.
