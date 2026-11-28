# Evidence Record Template

Use one Evidence record per independently reusable source observation. Evidence v2 is source-neutral; locator semantics are owned by the Source Adapter.

```yaml
schema_version: 2
evidence_id: <stable-evidence-id>
source_id: <manifest-source-id>
revision_id: <immutable-revision-id>
locator:
  type: <adapter-defined-locator-type>
  value: <adapter-defined-scalar-or-structured-payload>
evidence_type: <profile-appropriate-evidence-category>
status: valid # valid | unverified | stale | inaccessible | conflicting | redacted
# Optional:
# checked_at: "<ISO-8601 timestamp>"
# excerpt: "<short safe excerpt>"
```

Rules:
- The Source ID and Revision ID must resolve in the Source Manifest.
- The locator type and payload must be resolvable by that Source's Adapter at that exact revision.
- Do not add source-specific top-level fields such as `repository_id`, `commit`, or `path`.
- Keep excerpts short and redact secrets / sensitive values.
- Derived-tool provenance is supplemental and never replaces the original source locator.
