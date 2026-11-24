# Code Analysis Snapshot Template

This is a normalized, provider-neutral snapshot. Keep provider-native IDs and raw artifact paths as provenance; do not make them the only canonical identities.

```yaml
schema_version: 1
analysis_id: <stable-analysis-id>
repository_id: <repository-id>
source_commit: <full-40-character-commit-sha>
created_at: <timestamp>

provider:
  id: codewiki
  version: <exact-version-or-commit>
  mode: mcp # mcp | cli | other
  configuration_digest: <sha256-or-null>
  raw_artifacts:
    - <candidate-relative-path>

scope:
  included_paths:
    - src/
    - include/
  excluded_paths:
    - third_party/
    - build/
  profile_ids: [qnx]
  build_configuration_id: <known-id-or-null>
  compile_commands_digest: <sha256-or-null>

coverage:
  execution_status: COMPLETED # NOT_RUN | RUNNING | COMPLETED | PARTIAL | FAILED
  coverage_status: partial # not_started | partial | complete
  files_discovered: <integer-or-null>
  files_analyzed: <integer-or-null>
  files_skipped: <integer-or-null>
  components_indexed: <integer-or-null>
  relations_indexed: <integer-or-null>
  unresolved_relations: <integer-or-null>
  unsupported_files: <integer-or-null>
  limitations:
    - <explicit-parser-or-scope-limitation>

modules:
  - module_id: <repository-scoped-stable-id>
    provider_module_id: <provider-id-or-null>
    name: <display-name>
    parent_module_id: <module-id-or-null>
    component_ids:
      - <component-id>
    grouping_status: candidate # confirmed | candidate | unknown
    rationale: <evidence-backed-rationale>

components:
  - component_id: <canonical-component-id>
    provider_component_id: <provider-id-or-null>
    kind: function # file | namespace | class | struct | enum | function | method | variable | type_alias | interface | macro | build_target
    qualified_name: <qualified-symbol-or-null>
    signature: <signature-or-null>
    path: <repository-relative-path>
    start_line: <integer-or-null>
    end_line: <integer-or-null>
    identity_quality: strong # strong | weak
    module_id: <module-id-or-null>

relations:
  - relation_id: <stable-relation-id>
    from_id: <component-or-module-id>
    relation_type: depends_on # use calls only with call-site and target-resolution evidence
    to_id: <component-id-or-external-target>
    source_locators: # original source locations; may be empty when the provider exposes no direct locator
      - path: <repository-relative-path>
        locator_type: symbol # line_range | symbol | config_key | artifact
        locator: <symbol-or-exact-source-locator>
    provider_artifact_locator:
      artifact_path: <candidate-relative-raw-artifact-path>
      record_locator: <JSON-pointer-or-provider-record-key>
    resolution_status: resolved # resolved | unresolved | ambiguous | external | unsupported
    verification_status: candidate # verified | inferred | unknown | stale | contradicted
    evidence_ids:
      - <evidence-id>
    limitations:
      - <explicit-limitation>

diagrams:
  - diagram_id: <stable-diagram-id>
    diagram_type: call_graph
    page_id: <owning-page-id>
    source_relation_ids:
      - <relation-id>
    evidence_ids:
      - <evidence-id>
    generator: normalized-graph-renderer
    generator_version: <version>
    syntax_validation: PASS # PASS | FAIL | NOT_RUN
    semantic_review_status: candidate # candidate | reviewed | rejected
    limitations:
      - <explicit-limitation>
```

## Rules

- The example values are placeholders, not facts about a real repository.
- Use the canonical enums in `docs/code-analysis-model.md`; this template does not authorize inventing missing fields.
- Store this file and its referenced raw artifacts inside the candidate Change Set.
- The snapshot source commit must match the Source Manifest for the same Repository.
- Keep unresolved relations and partial coverage visible.
