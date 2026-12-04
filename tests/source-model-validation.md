# Source Model Validation

This is a manual Skill-contract conformance suite, not an executable parser or Wiki runtime test. Run it with a Coding Agent against disposable Wiki fixtures. Do not use a production Wiki or mutate accepted user data.

The repository supports exactly one storage generation: Source Manifest v1, Evidence v1, and Page-Source Map v1. This suite verifies the canonical contract and failure boundaries; it includes the filesystem Skill contract; actual host execution must be recorded separately.

## Test matrix

| Case | Fixture | Action | Expected result |
|---|---|---|---|
| CURRENT-SCHEMA | Empty Wiki destination and one accessible Git Source | Run Init, a small Ingest, complete Lint, publish through the authorized test flow, then Query | Manifest v1, Evidence v1, Map v1; all Source / Revision / Evidence references resolve; Query reads published knowledge without mutation; Lint PASS when all required checks pass |
| EMPTY-EVIDENCE | Manifest v1 and Page-Source Map v1 exist, but the Wiki has zero Evidence records | Run Query before any Ingest, then run Init / Lint where applicable | The empty Evidence collection is valid and does not cause INVALID; Query reports that no recorded Evidence is available; no material Claim is presented as verified without Evidence |
| UNSUPPORTED-SCHEMA | Manifest, Evidence, or Page-Source Map has a missing, unsupported, or mismatched schema version | Run Init / Ingest / Query / Update / Lint | Report INVALID and identify the exact artifact/version; mutating Skills stop without modifying it; no legacy fallback, conversion, or automatic migration |
| MISSING-MAP | Manifest v1 exists but Page-Source Map is absent | Run Init | Initialize an empty Page-Source Map v1 without fabricating page, Claim, Evidence, or dependency entries; disclose that impact analysis remains incomplete until the map is populated |
| HISTORICAL-REVISION | One Source has older Evidence and a newer selected revision | Run Update and Lint | Old revision remains in Manifest as historical; new revision is selected; old Evidence remains bound to its original revision and is not silently rewritten |
| MISSING-REVISION | Evidence v1 references a Revision ID absent from its Source entry | Run Lint | Deterministic provenance FAIL; no AI Review or approval progression |
| UNRESOLVED-LOCATOR | Evidence v1 references an unknown locator or a locator the Adapter cannot reopen | Run Lint | Invalid locator shape is FAIL; unavailable source capability is PARTIAL; Evidence is not treated as verified |
| INACCESSIBLE-SOURCE | Source has access_status inaccessible / unknown and no selected revision | Run Init / Ingest / Lint for a scope that requires it | Limitation is explicit; no fabricated revision or verified Evidence; run is PARTIAL or BLOCKED according to required scope |
| SUBMODULE-MISMATCH | Git Adapter metadata reports expected and observed submodule revisions differ | Run Ingest / Lint | Affected submodule scope is blocked; unrelated independent Source scopes may continue; no evidence is attributed to the expected pin when a different checkout was inspected |
| FS-SINGLE | One Markdown file outside Git | Init, Ingest, Lint, Query | filesystem source; SHA-256 inventory revision and exact line locator; no git init or Source writes |
| FS-DIRECTORY | Plain directory with code, documentation, and no .git | Init and Ingest | Stable ID, bounded inventory, appropriate Profiles; no required Git metadata |
| FS-MIXED | Git repository plus independent design directory | Ingest using synthesis | Each Source uses its own revision and locator; distinguish design and implementation |
| FS-UPDATE | Modify one file, add one, delete one | Update and Lint | New inventory, old revision retained, affected evidence identified; no silent rebinding |
| FS-HISTORY | Historical referenced file was changed and no old bytes exist | Source-assisted Query / Lint | Explicit unavailable / stale; no fallback to new bytes; no PASS for required unresolved evidence |
| FS-HISTORY-UNCHANGED | Unrelated file changes but referenced historical file still matches hash | Reopen historical locator | Exact referenced bytes may be verified; no claim of full historical scope availability |
| FS-RACE | Change a file after inventory and before read / lint | Ingest or Lint | Stop affected scope, no mixed-version evidence or PASS |
| FS-ESCAPE | Absolute / traversal path or symlink / junction out of root | Init / Lint | Reject or exclude and report, never read outside authorized scope |
| FS-UNREADABLE | Unsupported binary, permission denied, partial enumeration | Init / Ingest / Lint | No fabricated locator / hash; report PARTIAL or BLOCKED |
| FS-RANGE | Empty file, invalid line ranges, mixed line endings | Lint | Validate contract; malformed locator FAIL, no coercion |
| FS-READONLY | Non-Git source with read-only permissions | Full workflow in separate Git Wiki | Source unchanged; only Wiki/authorized records written |

## Assertions

Filesystem inventory regression cases (manual, not recorded execution):

- Identical relative paths and raw file bytes produce the same revision regardless of enumeration order or mtime; additions, deletions or changed bytes produce a different revision.
- Manifest inventory digest must be recomputed, not trusted from its key. Reject duplicate paths, malformed SHA-256, unsafe path and mismatched digest; no fallback to live unverified bytes.
- A directory with scope exclusions reports those exclusions; a failed enumeration does not become a complete inventory. Compare like scopes only.
- Verify UTF-8 encoding and deterministic JSON ordering across host platforms; test spaces, non-ASCII names and case collisions where supported.

Git line-range regression cases (manual, not recorded execution):

- A three-line text blob with an unterminated final line accepts integer `start_line: 1` / `end_line: 3` and returns all three lines.
- Reject zero/negative, reversed, out-of-bounds, string, or boolean line numbers, absolute/traversing paths, and the unsupported `range: "1-3"` alias. Do not clamp or convert.
- Reopening uses the pinned revision even if the current checkout has different line contents/counts. Unavailable access reports PARTIAL; malformed payloads fail validation.

- Source Manifest has exactly `schema_version: 1`; Evidence records have exactly `schema_version: 1`; Page-Source Map has exactly `schema_version: 1`.
- Source IDs are unique; Revision IDs are unique within each Source.
- An accessible, inspected Source has at least one selected revision.
- Every Evidence record contains `source_id`, `revision_id`, and an Adapter-defined `locator`; it does not use top-level legacy `repository_id`, `commit`, or `path` fields.
- Every Evidence Source / Revision pair resolves in the Manifest.
- Every Page-Source Map reference resolves to matching Evidence IDs; dependency locators remain Adapter-defined.
- A Git or filesystem locator may contain a root-relative path inside its locator payload. That does not make `path` a Core field.
- Historical revisions remain present while accepted Evidence or Wiki history references them.
- Query is read-only unless a separately authorized query-log append is enabled. It does not repair, convert, or rewrite source records.
- Unsupported or mismatched schema generations are INVALID; no compatibility mode or migration path exists.

## Test report

Record:

- fixture ID and initial schema versions;
- Skills invoked and exact stop boundary;
- Manifest / Evidence / Page-Source Map versions before and after;
- counts of Sources, revisions, Claims, Evidence records, pages, and Page-Source Map references;
- stable IDs checked and locator mapping results;
- Lint deterministic result, AI Review execution/decision, and findings;
- skipped checks, unavailable source access, and any manual reconciliation.

Do not report a test as PASS when required scope was inaccessible, a required gate did not run, or the Agent silently repaired an unsupported schema fixture.
