# Page-Source Map Template

The Page-Source Map is the reverse index for incremental updates. It links each substantive Wiki page to the Claims and source revisions it depends on. Source-native locators are interpreted by the corresponding Adapter; the Core does not require a generic path field.

New workspaces use schema version 2. Existing schema-version-1 repository maps remain supported in legacy mode until explicitly migrated; see [Source Model Migration](../docs/source-model-migration.md).

```yaml
schema_version: 2
pages:
  - page_id: <stable-page-id>
    path: wiki/<profile-or-knowledge-scope>/<page>.md
    page_type: <profile-defined-page-type>
    content_status: candidate # candidate | accepted | stale | superseded
    claim_ids:
      - <claim-id>
    source_refs:
      - source_id: <stable-source-id>
        revision_id: <immutable-revision-id>
        evidence_ids:
          - <evidence-id>
        dependency_locators:
          - type: <adapter-defined-locator-type>
            value: <adapter-defined-payload>
          # Git example: { type: git.path, value: src/main.cpp }
    # Include only when these dependencies / review details are known:
    # depends_on_pages: [<page-id>]
    # last_reviewed_change_id: <change-id>
    # last_reviewed_wiki_commit: <full-commit-sha>
    # last_reviewed_at: <timestamp>
```

## Rules

- Page content status is candidate / accepted / stale / superseded. Change Set approval status is tracked separately.
- `page_id`, `path`, `page_type`, `content_status`, `claim_ids`, and `source_refs` are required for substantive pages.
- Each source reference identifies one exact Source + Revision pair. Group Evidence IDs by that pair.
- Every Evidence ID must resolve to an Evidence record with the same Source ID and Revision ID.
- `dependency_locators` records additional inspected source dependencies needed for impact analysis. They are source-native and Adapter-defined; they do not support Claims by themselves. Include them only when they add dependency coverage beyond the Evidence locators.
- Do not duplicate a generic path list in the Core. For Git, use the Git Adapter's path locator; other Adapters define their own locator representation.
- Update only after the page and referenced sources have been inspected.
- Include downstream page dependencies only when they are known.
- Preserve references to historical revisions while accepted or historical knowledge still depends on them.
- A missing or incomplete map makes impact analysis PARTIAL; do not assume no impact.
