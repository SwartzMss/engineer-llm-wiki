# Process Coverage Report

## Metadata

- Report ID:
- Run ID:
- Change ID:
- Source Manifest path / schema version / digest:
- Wiki base / candidate commit:
- Scope mode: full_manifest / selected_processes
- Selected Process IDs:
- Out-of-scope reason:
- Timestamp:

## Process inventory

List every Process in the Source Manifest exactly once, including out-of-scope entries.

| Process ID | Lifecycle status | Repository mappings | Manifest disposition | Page ID / path | Decision reference | Follow-up Task ID | Scope | Result / finding |
|---|---|---|---|---|---|---|---|---|

## Summary

| Metric | Count |
|---|---:|
| Declared Processes | |
| In-scope Processes | |
| Documented | |
| Intentionally omitted with valid decision | |
| Deferred | |
| Pending / missing disposition | |
| Out of scope | |
| Invalid / orphaned Process pages | |

- Selected-scope result: PASS / FAIL / PARTIAL
- Manifest-wide result: PASS / FAIL / PARTIAL
- Source inventory limitations:
- Unresolved Repository-to-Process mappings:
- Inaccessible / mismatched repositories:
- Required follow-up actions:

## Acceptance rules

- PASS for the selected scope requires every in-scope Process to be either \`documented\` with a valid page and Page-Source Map entry, or \`intentionally_omitted\` with a resolvable human approval decision.
- \`pending\` or \`deferred\` in-scope entries make the selected-scope result FAIL.
- A selected-processes PASS is not a manifest-wide PASS. Out-of-scope gaps remain visible.
- Manifest-wide PASS requires \`full_manifest\` scope, complete source inventory for the relevant repositories, and a valid disposition for every declared Process.
- This report proves delivery completeness relative to the declared Source Manifest. It does not prove that undiscovered processes are absent; incomplete source discovery or inaccessible repositories must remain PARTIAL/BLOCKED.
