# Source Manifest Template

The Source Manifest records logical sources and the immutable revisions used by this Wiki. It is source-neutral: the Core does not impose a fixed source-kind or file-format list. Each Source Adapter owns its revision semantics and optional adapter metadata.

New workspaces use schema version 4. Existing schema-version-3 repository manifests remain supported in legacy mode until explicitly migrated; see [Source Model Migration](../docs/source-model-migration.md).

```yaml
schema_version: 4
manifest_id: <stable-manifest-id>
generated_at: <ISO-8601-timestamp>
sources:
  - id: <stable-source-id>
    name: <display-name>
    adapter: <adapter-id>
    reference: <canonical-remote-or-stable-source-reference>
    access_status: accessible # accessible | inaccessible | unknown
    revisions:
      - id: <immutable-revision-id>
        status: selected # selected | historical | inaccessible | mismatch
        display_ref: <optional-informational-ref>
        observed_at: <optional-ISO-8601-timestamp>
    # Optional Adapter-owned metadata. Example fields for the Git Adapter only:
    # adapter_metadata:
    #   workspace_path: .
    #   checkout_status: clean # clean | dirty | uninitialized | inaccessible | mismatch
    #   agents_files:
    #     - path: AGENTS.md
    #       read_status: read # read | not_found | inaccessible | not_read
    #   submodules:
    #     - path: <submodule-path>
    #       source_id: <stable-submodule-source-id>
    #       expected_revision_id: <full-commit-sha>
    #       observed_revision_id: <full-commit-sha-or-omitted>
    #       status: matches_pin # matches_pin | mismatch | uninitialized | inaccessible
```

## Rules

- `id` identifies the logical source and remains stable across revisions. Preserve existing repository IDs when migrating them to Source IDs.
- `adapter` identifies the Adapter that resolves the source and its locators. Adapter names are extensible; this template defines no fixed Adapter or file-format allowlist.
- `reference` is a canonical, controlled source reference. Omit it when no safe stable reference exists; never include credentials or secret query parameters.
- Each `revisions[].id` is an immutable revision identifier interpreted by its Adapter. For Git, use the full commit SHA. A branch, tag, timestamp, filename, or title alone is not an immutable revision.
- `selected` means the revision is in the current analysis scope. Multiple revisions of one source may be selected for an explicit comparison. Keep revisions referenced by existing Evidence as `historical`; do not delete their identity during an update.
- `access_status` describes source accessibility. Adapter-specific states such as Git checkout cleanliness belong under `adapter_metadata`.
- An accessible Source that was actually inspected must have at least one `selected` revision. An inaccessible or unresolved Source may have no selected revision.
- `adapter_metadata` is optional and Adapter-owned. Do not promote one Adapter's fields into the Core contract without a demonstrated cross-Adapter need.
- Record only sources and revisions actually selected or inspected. Do not turn the Manifest into an inventory of every available source.
- If a source revision cannot be resolved, record the limitation honestly and do not create verified Evidence against it.
- Keep secrets and environment-specific credentials out of the Manifest.
- Do not infer architecture, behavior, module boundaries, or relationships from source metadata alone.
- Preserve historical revisions while any Claim, Evidence, Page-Source Map, Change Set, or accepted Wiki history references them.
- For Git submodules, retain the parent pin and actual checkout state in Git Adapter metadata. If a submodule is independently analyzed, give it its own Source entry and Source ID.
- Legacy Process-oriented records may be retained as historical provenance. New manifests do not require Process inventory or coverage fields.
