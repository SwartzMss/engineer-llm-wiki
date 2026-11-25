# Source Manifest Template

The Source Manifest is both the pinned source-provenance index and the declared Process inventory. Schema version 2 adds an explicit Wiki delivery disposition for every declared Process. Replace placeholders only with values discovered from the real superproject and repositories. Never invent repository names, commits, processes, or profile applicability.

```yaml
schema_version: 2
manifest_id: <stable-manifest-id>
generated_at: <ISO-8601-timestamp>
system:
  id: <stable-system-id>
  name: <display-name>
superproject:
  repository_id: <stable-repository-id>
  path: .
  commit: <full-40-character-commit-sha>
  branch: <informational-branch-name>
platform_profiles:
  - id: qnx
    os: QNX
    deployment_context: unknown
  - id: android
    os: Android
    deployment_context: unknown
  - id: linux-tbox
    os: Linux
    deployment_context: TBOX
repositories:
  - id: <repository-id>
    path: <submodule-path>
    remote: <canonical-repository-url-or-omitted>
    expected_commit: <full-40-character-superproject-pinned-sha>
    checked_out_commit: <full-40-character-actual-sha-or-null>
    checkout_status: matches_pin # matches_pin | mismatch | uninitialized | inaccessible
    branch: <informational-branch-name>
    agents_files:
      - path: AGENTS.md
        read_status: read # read | not_found | inaccessible | not_read
process_inventory:
  discovery_status: partial # complete | partial | blocked
  inspected_repository_ids: []
  uninspected_repository_ids: []
  limitations: []
processes:
  - id: <process-id>
    display_name: <display-name>
    lifecycle_status: active # active | candidate | deprecated_candidate | retired_confirmed
    wiki_coverage:
      status: pending # pending | documented | intentionally_omitted | deferred
      page_id: null
      page_path: null
      reason: null
      decision_ref: null # path to an approved Process Omission Decision record
      follow_up_task_id: null
repository_process_mappings:
  - repository_id: <repository-id>
    process_id: <process-id>
    status: confirmed # confirmed | candidate | unknown | rejected
    evidence_refs:
      - <evidence-id>
    responsibility_note: "<bounded responsibility>"
process_profile_mappings:
  - process_id: <process-id>
    profile_id: qnx
    support_status: supported_verified # supported_verified | present_unverified | unsupported_verified | unknown
    evidence_refs:
      - <evidence-id>
    constraints: []
```

## Process Wiki coverage dispositions

Each Process MUST have exactly one `wiki_coverage` object:

| Status | Required fields | Completeness meaning |
|---|---|---|
| `pending` | No page, decision, or follow-up refs | Declared but not yet delivered; incomplete |
| `documented` | `page_id` and `page_path` | Canonical Process overview page exists and is mapped |
| `intentionally_omitted` | Non-empty `reason` and resolvable `decision_ref` | Explicitly excluded by an authorized human decision |
| `deferred` | Non-empty `reason` and resolvable `follow_up_task_id` | Known gap with a tracked follow-up; still incomplete |

For statuses that do not use a field, set that field to null. Do not leave stale page references on an omitted or deferred Process.

## Rules

- Pin the superproject and every relevant repository to the exact full commit SHA inspected.
- For submodules, record both the expected pinned commit and actual checked-out commit. A mismatch blocks ingestion for that repository.
- For standalone source repositories, record the inspected commit as both expected_commit and checked_out_commit when applicable.
- Record AGENTS.md paths and whether each was read, absent, or inaccessible.
- Repository-to-Process and Process-to-Profile are separate mappings.
- A repository may implement multiple processes; a process may span multiple repositories.
- Process profile support must not be inferred from repository-level profile observations.
- Use `confirmed` only with direct evidence or explicit project-owner confirmation.
- Use `unknown` when evidence is insufficient; do not fill gaps with guesses.
- The remote URL is optional; never include credentials in it.
- Keep secrets and environment-specific credentials out of the manifest.
- process_inventory.discovery_status is complete only when the superproject and every repository declared in this Manifest were inspected for Process discovery at their pinned revisions; inspected_repository_ids must list them all and uninspected_repository_ids must be empty. Otherwise use partial or blocked and explain the limitations.
- Update source provenance only after the corresponding source revision has been inspected. Update `wiki_coverage` only after the corresponding page/disposition and its required references exist.
- `documented` points to exactly one canonical Process overview page. The page must declare `type: process` and the same `process_id`; it must exist in the Page-Source Map. Profile-specific and supporting pages do not replace this primary page.
- `intentionally_omitted` is never an AI inference or a synonym for unknown. The referenced Process Omission Decision record must explicitly approve omission of this Process.
- `deferred` requires a real follow-up Analysis Task ID and never counts as complete.
- Process lifecycle, Repository-to-Process mapping status, Analysis Task coverage, page content status, and `wiki_coverage.status` are independent fields.
- Approval binds to the manifest version/digest and relevant source revisions. See docs/human-review.md.
- Legacy schema-version-1 manifests remain readable for provenance, but cannot pass Process Coverage Lint until migrated to schema version 2 and every Process has an explicit `wiki_coverage` disposition. Migration must not convert missing entries to `intentionally_omitted` or `documented` by assumption.
