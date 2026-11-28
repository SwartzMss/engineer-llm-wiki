# Change Set Record Template

A Change Set groups one proposed Wiki update through the unified Lint gate (deterministic checks plus AI Review), human decision, and publication. This template uses the shared Source ID / Revision ID reference shape. Set `source_manifest.version` to the actual Manifest generation (3 for legacy, 4 for v4); in a legacy workspace, Source ID / Revision ID are aliases for repository_id / full commit SHA. Historical Change Sets retain their original field names and are not rewritten.

```yaml
change_id: <stable-change-id>
purpose: "<bounded change description>"
origin: source_update # init | ingest | source_update | query_capture | maintenance
query_capture_path: null
changed_artifact_paths: []
status: draft
run_outcome: null # PASS | PARTIAL | BLOCKED | FAIL
review_execution_status: NOT_RUN
review_decision: null
review_invocation_id: null
created_at: <ISO-8601-timestamp>
updated_at: <ISO-8601-timestamp>
base_wiki_commit: <full-commit-sha>
candidate_wiki_commit: null
diff_digest: <digest-or-null>
snapshot_binding_ref:
  registry_id: <registry-id>
  binding_id: <binding-id>
  record_path: bindings/<binding-id>/binding.yaml
snapshot_binding_sha256: null
changed_pages:
  - page_id: <page-id>
    path: <wiki-relative-page-path>
changed_claim_ids: []
source_manifest:
  version: <3-or-4> # actual Source Manifest schema_version
  digest: <manifest-digest>
relevant_source_revisions:
  - source_id: <source-id>
    revision_id: <immutable-revision-id>
impact:
  dependent_pages: []
  impact_assessment: "<bounded impact summary>"
reports:
  init_report_id: null
  update_report_id: null
  lint_report_id: null
  lint_report_digest: null
human_decision_id: null
publication:
  authorized: false
  published_commit: null
  published_at: null
publication_record_ref: null
supersedes_change_id: null
```

## Rules

- Create a new Change Set for each materially new candidate attempt.
- Include administrative changes in the exact candidate diff and changed_artifact_paths.
- Keep rejected Change Sets immutable; retries use a new ID and link to the rejected predecessor.
- Bind approval to candidate/base revisions, diff digest, changed pages, Source Manifest version/digest, relevant Source / Revision pairs, and the unified Lint Report ID/digest.
- Any material post-approval change makes approval stale.
- Do not authorize publication or set published_commit until a human explicitly authorizes publication.
- A candidate is not accepted knowledge until publication is recorded.
- Follow docs/snapshot-binding.md and docs/publication-recovery.md for exact candidate binding and safe retry.
