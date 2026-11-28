# Source Manifest Template

The Source Manifest is the authoritative inventory of source repositories and pinned revisions used by the Wiki. It is not an inventory of every runtime process or architecture concept.

```yaml
schema_version: 3
manifest_id: <stable-manifest-id>
generated_at: <ISO-8601-timestamp>
repositories:
  - id: <stable-repository-id>
    name: <display-name>
    path: .
    remote: <canonical-repository-url-or-omitted>
    commit: <full-40-character-commit-sha>
    branch: <informational-branch-name>
    checkout_status: clean # clean | dirty | uninitialized | inaccessible | mismatch
    agents_files:
      - path: AGENTS.md
        read_status: read # read | not_found | inaccessible | not_read
    submodules:
      - path: <submodule-path>
        repository_id: <repository-id>
        expected_commit: <full-40-character-sha>
        checked_out_commit: <full-40-character-sha-or-null>
        status: matches_pin # matches_pin | mismatch | uninitialized | inaccessible
```

## Rules

- Pin every inspected source repository to its exact full commit SHA.
- Record the selected source repositories and any Git submodules that contribute source or configuration evidence.
- A declared submodule mismatch blocks analysis of that submodule scope; independent source scopes may continue.
- Record AGENTS.md paths and whether they were read, absent, or inaccessible.
- Keep the remote URL canonical and free of credentials.
- Keep secrets and environment-specific credentials out of the Manifest.
- Do not infer architecture, behavior, module boundaries, or runtime relationships from repository metadata alone.
- Update provenance only after inspecting the corresponding source revision.
- A Manifest may contain one repository. Multiple repositories do not imply a mandatory System or Process model.
- Legacy Process-oriented Manifest records may be retained as historical provenance, but new Init runs use schema version 3 and do not require Process inventory or wiki_coverage.
