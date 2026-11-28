# Source Model v4 Compatibility Validation

This is a manual Skill-contract conformance suite, not an executable parser or Wiki runtime test. Run it with a Coding Agent against disposable Wiki fixtures. Do not use a production Wiki or mutate accepted user data.

The suite verifies the storage-mode boundary, stable identity mapping, and evidence traceability. It does not claim that any non-Git Source Adapter is implemented.

## Test matrix

| Case | Fixture | Action | Expected result |
|---|---|---|---|
| V4-NEW | Empty Wiki destination and one accessible Git Source | Run Init, a small Ingest, complete Lint, publish through the authorized test flow, then Query | Manifest v4, Page-Source Map v2, Evidence v2; Query reads the published knowledge without mutation; Lint PASS when all required checks pass |
| V3-LEGACY | Existing Manifest v3, legacy Evidence shape, Map v1 | Run Init / Ingest / Query / Update / Lint without requesting migration | Manifest v3, legacy Evidence, and Map v1 are preserved; new Evidence / Map records retain legacy shape; workflow bindings use Source / Revision aliases; Query is read-only; Lint can PASS |
| MIXED-GENERATION | Manifest v4 with one legacy Evidence record or Map v1, or Manifest v3 with Map v2 / Evidence v2 | Run Init / Ingest / Query / Update / Lint | Lint FAIL / INVALID for mixed schema generations; mutating Skills stop rather than silently rewrite; Query reports the invalid mode without mutation |
| V3-TO-V4 | Complete valid legacy workspace with Claims, Evidence, paths, and source refs | Run the explicit migration procedure as one candidate Change Set | Manifest v4, Evidence v2, Map v2; stable Source / Revision / Claim / Evidence / Page IDs; all old paths retained in Git locators or dependency locators; complete Lint can PASS |
| LEGACY-MISSING-MAP | Manifest v3 workspace has no Page-Source Map | Run Init | Initialize a v1 Page-Source Map; do not create a v2 map or migrate the Manifest |
| HISTORICAL-REVISION | One Source with an older Evidence revision and a newer selected revision | Run Update and Lint | Old revision remains in Manifest as historical; new revision is selected; old Evidence remains resolvable and is not silently rewritten |
| MISSING-REVISION | Evidence v2 references a Revision ID absent from its Source entry | Run Lint | Deterministic provenance FAIL; no AI Review or approval progression |
| UNRESOLVED-LOCATOR | Evidence v2 references an unknown locator or a locator the Adapter cannot reopen | Run Lint | Invalid locator shape is FAIL; unavailable source capability is PARTIAL; Evidence is not treated as verified |
| INACCESSIBLE-SOURCE | Source has access_status inaccessible / unknown and no selected revision | Run Init / Ingest / Lint for a scope that requires it | Limitation is explicit; no fabricated revision or verified Evidence; run is PARTIAL or BLOCKED according to required scope |
| SUBMODULE-MISMATCH | Git Adapter metadata reports expected and observed submodule revisions differ | Run Ingest / Lint | Affected submodule scope is blocked; unrelated independent Source scopes may continue; no evidence is attributed to the expected pin when a different checkout was inspected |

## Assertions

Query in either storage mode must remain read-only unless a separately authorized query-log append is enabled. It must not migrate, repair, or rewrite source records.

For a v4 workspace:

- Source IDs are unique; Revision IDs are unique within each Source.
- An accessible, inspected Source has at least one selected revision.
- Every Evidence v2 record contains `source_id`, `revision_id`, and `locator`; it does not use top-level legacy `repository_id`, `commit`, or `path`.
- Every Evidence Source / Revision pair resolves in the Manifest.
- Every Page-Source Map v2 reference resolves to matching Evidence IDs; dependency locators remain Adapter-defined.
- A Git locator may contain a repository-relative path inside its locator payload. That does not make `path` a Core field.
- Historical revisions remain present while accepted Evidence or Wiki history references them.

For a legacy workspace:

- Manifest v3, legacy Evidence shape, and Page-Source Map v1 remain a consistent unit.
- Legacy Evidence / Map `repository_id` values resolve to `Manifest.repositories[].id` (the v3 Manifest does not use a `repository_id` field on repository entries).
- Init / Ingest / Update do not write Evidence v2 or Page-Source Map v2 into the legacy workspace.
- New workflow bindings use Source ID / Revision ID aliases that resolve to the same legacy repository_id / full commit pairs.
- Change Set, Snapshot Binding, Lint Report, and Human Decision bind the same relevant source pairs.
- Migration is explicit, candidate-based, and atomic; failed migration leaves the accepted base unchanged.

## Test report

Record:

- fixture ID and initial schema generation;
- Skills invoked and exact stop boundary;
- Manifest / Evidence / Page-Source Map versions before and after;
- counts of Sources, revisions, Claims, Evidence records, pages, and Page-Source Map references;
- stable IDs checked and locator mapping results;
- Lint deterministic result, AI Review execution/decision, and findings;
- skipped checks, unavailable source access, and any manual reconciliation.

Do not report a test as PASS when required scope was inaccessible, a required gate did not run, or the Agent silently repaired a mixed-generation fixture.
