# Code Analysis Report Template

## Run Metadata

- Analysis ID:
- Analysis method: skill_source_inspection / tree_sitter_assisted / external_provider_assisted
- C/C++ scope: Tree-sitter preflight and normalized artifacts are mandatory, even when an external provider is also used; a blocked parser run cannot produce a completed report.
- Repository ID:
- Pinned source commit:
- Tree-sitter runtime / C grammar / C++ grammar / extractor versions (required for C/C++ scope; otherwise N/A):
- External provider / exact version / invocation mode: not used unless explicitly selected
- Included and excluded paths:
- Profile / build-configuration scope:
- Candidate Change ID:
- Bounded Analysis Task IDs:

## Execution and Coverage

- Execution status: NOT_RUN / RUNNING / COMPLETED / PARTIAL / FAILED
- Coverage status: not_started / partial / complete (declared scope only)
- Files discovered / inspected / skipped:
- Tree-sitter parser files inspected / skipped / syntax errors (required for C/C++ scope):
- Components documented (selected, non-exhaustive):
- Relations documented:
- Unresolved / ambiguous relations:
- Unassigned components:
- Explicit exclusions and uninspected paths:

## Module Results

| Module ID | Name | Parent | Selected component count | Mapping status | Evidence |
|---|---|---|---:|---|---|

## Important Code Findings

| Component / Relation | Finding | Source locator | Verification status | Limitation |
|---|---|---|---|---|

## Diagram Results

| Diagram ID | Type | Page | Source relations / evidence | Syntax status | Semantic status |
|---|---|---|---|---|---|

## Unresolved Questions and Limitations

- Ambiguous module boundaries:
- Unresolved call targets / virtual dispatch / callbacks / function pointers:
- Macros / conditional compilation / generated code:
- Build and profile variants not inspected:
- Missing or inaccessible files:
- Required targeted source/test/trace inspection:

## Persisted Artifacts

- Normalized snapshot:
- Tree-sitter normalized artifacts and checksums (required for C/C++ scope):
- Optional external-provider artifacts:
- Module pages proposed:
- Component index:
- Page-Source Map entries proposed:

## Conclusion

State what the bounded source inspection establishes, what remains unknown, and whether the acceptance criteria for the declared scope were met. Never claim whole-repository or all-profile completeness without evidence.
