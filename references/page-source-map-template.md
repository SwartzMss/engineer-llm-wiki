# Page-Source Map Template

The Page-Source Map is the reverse index for incremental updates. Keep one entry per substantive Wiki page. Include only fields that describe real dependencies; omit optional keys when they do not apply.

```yaml
schema_version: 1
pages:
  - page_id: <stable-page-id>
    path: wiki/repositories/<repository-id>/overview.md
    page_type: process
    content_status: candidate # candidate | accepted | stale | superseded
    claim_ids:
      - <claim-id>
    source_refs:
      - repository_id: <repository-id>
        commit: <full-40-character-commit-sha>
        paths:
          - src/main.cpp
        evidence_ids:
          - <evidence-id>
    # Include only when these dependencies / review details are known:
    # depends_on_pages: [<page-id>]
    # last_reviewed_change_id: <change-id>
    # last_reviewed_wiki_commit: <full-commit-sha>
    # last_reviewed_at: <timestamp>
```

## Rules

- Page content status is candidate / accepted / stale / superseded. Change Set approval status is tracked separately.
- `page_id`, `path`, `page_type`, `content_status`, `claim_ids`, and `source_refs` are required for substantive pages.
- Update only after the page and referenced sources have been inspected.
- List paths at the granularity needed for impact analysis; avoid a generic repository-wide dependency unless the page truly depends on the entire repository.
- Include downstream page dependencies only when they are known, such as Repository → Module → Component.
- Keep source commits separate per repository.
- A missing or incomplete map makes impact analysis PARTIAL; do not assume no impact.
