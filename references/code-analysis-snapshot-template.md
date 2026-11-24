# Code Analysis Snapshot Template

This is an immutable record of one bounded code-knowledge analysis pass. The default method is direct Skill-driven source inspection; an external provider is optional and must never be assumed.

~~~yaml
schema_version: 1
analysis_id: <stable-analysis-id>
analysis_method: skill_source_inspection # skill_source_inspection | external_provider_assisted
repository_id: <repository-id>
source_commit: <full-40-character-commit-sha>
created_at: <timestamp>

# Omit or set null when no external provider was actually used.
provider: null
# Optional provider example:
# provider:
#   id: <provider-id>
#   version: <exact-version-or-commit>
#   adapter_version: <adapter-version>
#   invocation_mode: cli | mcp | other
#   configuration_digest: <sha256-or-null>
#   raw_artifacts:
#     - <candidate-relative-path-and-record-locator>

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
  task_ids:
    - <bounded-analysis-task-id>

coverage:
  execution_status: COMPLETED # NOT_RUN | RUNNING | COMPLETED | PARTIAL | FAILED
  coverage_status: complete # not_started | partial | complete; applies only to the declared scope
  files_discovered: <integer-or-null>
  files_inspected: <integer-or-null>
  files_skipped: <integer-or-null>
  components_documented: <integer-or-null>
  relations_documented: <integer-or-null>
  unresolved_relations: <integer-or-null>
  unassigned_component_ids:
    - <component-id>
  inventory_policy: selected_relevant_components_not_exhaustive
  limitations:
    - <explicit-scope-or-evidence-limitation>

modules:
  - module_id: <repository-scoped-stable-id>
    name: <display-name>
    parent_module_id: <module-id-or-null>
    component_ids:
      - <component-id>
    grouping_status: candidate # confirmed | candidate | ambiguous
    rationale: <evidence-backed-rationale>
    evidence_ids:
      - <evidence-id>

components:
  - component_id: <canonical-component-id>
    kind: function # file | namespace | class | struct | enum | function | method | variable | type_alias | interface | macro
    qualified_name: <qualified-symbol-or-null>
    signature: <signature-or-null>
    path: <repository-relative-path>
    start_line: <integer-or-null>
    end_line: <integer-or-null>
    identity_quality: strong # strong | weak
    module_id: <module-id-or-null>
    evidence_ids:
      - <evidence-id>

relations:
  - relation_id: <stable-relation-id>
    from_id: <component-or-module-id>
    relation_type: calls # contains | defines | declares | includes | depends_on | calls | inherits | implements | reads | writes
    to_id: <component-id-or-explicit-unresolved-target>
    source_locators:
      - path: <repository-relative-path>
        locator_type: line_range # line_range | symbol | config_key | artifact
        locator: <exact-source-locator>
    # Optional; only populated for provider-assisted analysis.
    provider_artifact_locator: null
    resolution_status: resolved # resolved | unresolved | ambiguous | external | unsupported
    verification_status: candidate # verified | inferred | unknown | stale | contradicted
    evidence_ids:
      - <evidence-id>
    limitations:
      - <explicit-limitation>

diagrams:
  - diagram_id: <stable-diagram-id>
    diagram_type: module_dependency
    page_id: <owning-page-id>
    source_relation_ids:
      - <relation-id>
    evidence_ids:
      - <evidence-id>
    generator: skill_authored_mermaid
    generator_version: <model-or-workflow-version-if-known>
    syntax_validation: NOT_RUN # PASS | FAIL | NOT_RUN
    semantic_review_status: candidate # candidate | reviewed | rejected
    limitations:
      - <explicit-limitation>
~~~

## Rules

- Placeholder values are not facts about a real repository.
- coverage_status: complete means the declared bounded tasks met their acceptance criteria; it never means every symbol or every possible relation in the entire repository was discovered.
- The Component inventory is relevance-scoped, not an exhaustive compiler symbol table.
- The default analysis_method is skill_source_inspection; do not create fake provider IDs, versions, modes, configuration digests, or raw artifact paths.
- Every Module, Component, Relation, and Diagram must be traceable to the exact pinned source commit and evidence records.
- Preserve unresolved relations, unassigned components, exclusions, and limitations.
- Store this snapshot inside the candidate Change Set and bind it to the existing snapshot/approval workflow.
