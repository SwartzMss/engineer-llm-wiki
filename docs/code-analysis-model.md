# Repository-Scoped Code Analysis Model

## 1. Purpose and boundaries

This model adds implementation-level knowledge beneath the existing System / Process layer. It does not replace the Process-centric knowledge model.

- **System / Process** describe system behavior, lifecycle, deployment, interfaces, and cross-process responsibilities.
- **Repository** remains the versioned source boundary.
- **Module** describes a logical implementation grouping inside one Repository.
- **Code Component** describes a source-level entity such as a file, class, function, or type.
- **Code Relation** describes an evidenced structural relationship between code components.
- **Diagram Artifact** is a derived visualization of selected components, relations, and source evidence.

A Module is not automatically a Process, service, executable, runtime boundary, deployment unit, or security boundary. Directory proximity and build-target membership are clues, not sufficient proof of module responsibility.

For schema version 1, each Module belongs to exactly one Repository. A Process may map to Modules in several repositories, and a Repository may contain Modules used by several Processes. Cross-repository logical groupings are represented by Process-to-Module mappings or explicit relationships; do not merge repository-scoped Module identities.

## 2. Entities

| Entity | Stable identity | Purpose |
|---|---|---|
| Module | `module_id` scoped by `repository_id` | Logical repository-internal grouping with an optional parent |
| Code Component | `component_id` scoped by `repository_id` | File, namespace, class, struct, enum, function, method, variable, type alias, interface, macro, or other indexed code entity |
| Code Relation | `relation_id` | Directed or explicitly undirected relation between code components or modules |
| Diagram Artifact | `diagram_id` | Versioned diagram derived from relations and/or cited source evidence |
| Code Analysis Snapshot | `analysis_id` | Immutable record of one bounded Skill analysis pass; source inspection is the default and Tree-sitter / external providers are optional enhancements |

These are implementation-knowledge entities. They do not add or replace Claim, Evidence, Change Set, Review, Human Decision, or Publication state domains.

## 3. Identity and versioning

### Module identity

- A Module ID is stable within its Repository and must not be derived solely from a mutable display name or directory.
- Preserve an existing Module ID when the grouping remains materially the same.
- A split, merge, or materially changed boundary creates a candidate mapping and requires review; do not silently recycle IDs.
- Keep provider-native module IDs as optional provenance when an external analyzer is used, not as canonical Wiki IDs.
- Record parent-child membership explicitly. A module tree is a knowledge organization, not proof of runtime containment.

### Code Component identity

Use a repository-scoped canonical key based on component kind, normalized repository-relative path, qualified symbol name, and signature where available. Include overload-disambiguating signature information. File components use their repository-relative path.

Provider-native IDs may be retained as aliases when an external analyzer is used. In the default source-first workflow, derive canonical IDs from repository path, symbol identity, and signature. Do not treat a provider ID as permanently stable across provider versions or runs.

Anonymous symbols, generated code, macro-expanded entities, and entities without a reliable qualified name may require a locator-based provisional ID. Mark their identity quality as weak/candidate and reconcile them during updates rather than guessing continuity.

Line numbers are locators, not stable identities. Every component observation is bound to a full source commit SHA. Set `identity_quality` to `strong` when repository path, qualified symbol, and signature provide a stable key; use `weak` for anonymous, generated, macro-dependent, or locator-only identities that require reconciliation. Tree-sitter-derived Components may include `parser_artifact_locator` pointing to their exact normalized JSONL record.

## 4. Component kinds

Use the closest applicable kind and preserve the provider's original kind separately when needed:

- `file`
- `namespace`
- `class`
- `struct`
- `enum`
- `function`
- `method`
- `variable`
- `type_alias`
- `interface`
- `macro`
- `build_target` (only when build-system metadata or an explicitly used external provider supplies it)

Do not invent a component kind to force an unsupported source construct into the model. Unknown provider kinds remain explicit and are reported for adapter review.

## 5. Code relation semantics

Use only relationships supported by the extracted source facts:

| Relation | Meaning | Typical evidence |
|---|---|---|
| `contains` | Module / namespace / class structurally contains another component | Source scope or validated module tree |
| `defines` | File defines a symbol | Definition locator |
| `declares` | File declares a symbol | Declaration locator |
| `includes` | Source file includes another file/header | Include directive |
| `depends_on` | One code component or module depends on another | Explicit dependency/import/reference evidence |
| `calls` | A call site in one function references a callee | Call expression and resolution result |
| `inherits` | Class derives from another class | Base-class declaration |
| `implements` | Class provides an interface implementation | Explicit interface / override evidence |
| `reads` | Function reads a variable or field | Read access evidence from an analyzer that supports it |
| `writes` | Function writes a variable or field | Write access evidence from an analyzer that supports it |

A Code Relation record must include:

- `relation_id`, `from_id`, `relation_type`, and `to_id` (or an explicit external/unresolved target);
- `repository_id` and full `source_commit`;
- source locator(s), including the call-site line for `calls` where available;
- analysis snapshot reference (the analysis method is recorded at snapshot level);
- optional parser ID/runtime version/grammar version and parser_artifact_locator (candidate-relative JSONL record) when Tree-sitter supplied the syntax fact;
- optional provider ID/version and provider artifact path plus exact record locator / JSON pointer when an external analyzer supplied the relation;
- configuration/profile scope when it affects the result;
- `resolution_status`: `resolved`, `unresolved`, `ambiguous`, `external`, or `unsupported`;
- verification status aligned with Claim status: `verified`, `inferred`, `unknown`, `stale`, or `contradicted`;
- limitations and notes.

An unresolved call must remain unresolved. A name-only match is not proof of a resolved target. Virtual dispatch, function pointers, callbacks, templates, macros, dynamic loading, generated code, and conditional compilation may make a static call graph incomplete. Record the boundary instead of fabricating an edge.

A static `calls` edge is not a complete execution trace and does not prove that the call occurs on every path or at runtime in every profile. A `depends_on` edge is not automatically a Process runtime dependency.

### 5.1 Tree-sitter syntax extraction and artifact storage

The optional parser-assisted implementation uses Tree-sitter for **C and C++ syntax extraction only**. It is a first-party local helper, not an external Provider or separate service. Bounded Skill source inspection remains the default for every language, including C/C++; parser use is selected per task, not automatically required by file extension.

Snapshot `analysis_method` values are:

- `skill_source_inspection`: default Skill-driven bounded source inspection when Tree-sitter was not successfully used; this applies to C/C++ and non-C/C++ scopes alike.
- `tree_sitter_assisted`: the optional bundled Tree-sitter helper ran successfully and its normalized artifacts were persisted.
- `external_provider_assisted`: an explicitly selected external analyzer actually ran. Tree-sitter does not use this value.

A C/C++ source scope may use `skill_source_inspection` without any parser dependency. If an optional parser attempt fails, retain `skill_source_inspection` as the analysis method and record the parser attempt as `FAILED` / `NOT_RUN` without inventing artifact references.

Runtime and extraction contract:

- Run on a development host with CPython 3.10 or 3.12; this helper is not intended to run on the QNX target.
- Select Tree-sitter only when a specific task benefits from bulk syntax-level discovery, such as a large C/C++ symbol inventory or candidate include/call-site index. Do not run it merely because C/C++ source is present.
- If selected, use the exact pinned Python runtime and C/C++ grammar wheels from `scripts/code_analysis/requirements-tree-sitter.txt`. The helper verifies package versions and initializes both grammars before file discovery. If packages are missing, incompatible, or uninitializable, continue with bounded Skill source inspection; do not silently install dependencies.
- Install the repository-vendored wheels with `python scripts/code_analysis/install_tree_sitter.py` only after explicit user authorization. The installer verifies SHA256 against the committed manifest and uses `--no-index --find-links`; no PyPI access, source build, target-project compiler, Clang toolchain, compile, link, or execution is required. The bundled wheelhouse supports Linux/Windows x86_64 with CPython 3.10 and 3.12 (Linux wheels require glibc 2.17+).
- The helper inventories Git-tracked files at the exact pinned commit, applies explicit include/exclude scope and size limits, and writes only to the candidate Wiki workspace. It refuses a mismatched commit, dirty tracked source worktree, or output path inside the source repository.
- The initial grammar set is C and C++. A `.h` file is parsed as both C and C++; the parse with fewer syntax errors is selected, with C++ as the tie-breaker.
- Tree-sitter produces a concrete syntax tree (CST). The helper normalizes file, namespace, class, struct, enum, function/method, include-directive, and syntactic call-site observations into Components, Relations, and Evidence. It does not persist the full raw syntax tree by default.
- Persist normalized artifacts under `wiki/_meta/changes/<change-id>/code-analysis/<repository-id>/tree-sitter/`: `manifest.json`, `components.jsonl`, `relations.jsonl`, `evidence.jsonl`, and `diagnostics.json`. Record SHA-256 checksums, source commit, profile labels, parser/runtime version, grammar versions, extractor version, scope, counts, and parse diagnostics.
- Require `--snapshot-ref` to identify the candidate-relative `snapshot.yaml`. Every Component, Relation, and Evidence record uses that path as `analysis_snapshot_ref`; parser artifact locators use candidate-relative paths such as `wiki/_meta/changes/<change-id>/code-analysis/<repository-id>/tree-sitter/components.jsonl#L<n>`. The parser manifest is provenance metadata, not a substitute for the Code Analysis Snapshot.
- Function declarations emit `declares`; function definitions emit `defines`. When a declaration and definition in the same file have the same qualified name and declarator signature, they share a Component ID while retaining separate Evidence and Relation records.
- Include directives without a resolved target remain `unresolved`, not `external`. A call or include Relation ID incorporates the exact source byte span so multiple occurrences on the same line cannot overwrite one another. Source spans retain byte offsets and zero-based byte columns in addition to the human-readable line range.
- `profile_ids` and `build_configuration_id` are provenance labels only unless actual compile configuration was applied. The helper does not consume `compile_commands.json`, evaluate target macros, select preprocessor branches, or resolve include search paths.
- Syntactic call expressions are emitted with unresolved targets. A Tree-sitter call-site observation alone MUST NOT become a resolved `calls` edge. The Skill must inspect declarations, types, namespaces, overloads, and source context before promoting a target to resolved.
- Do not infer `reads`, `writes`, complete call graphs, CFGs, runtime sequences, or semantic data flow from the initial syntax extractor.
- If the optional parser is not selected or its wheels are unavailable, unsupported, or fail initialization, continue with `skill_source_inspection`. Record `NOT_RUN` / `FAILED` and the reason only when a parser attempt was made or the enhancement was requested. Do not create artifact references for failed runs. Only a task whose explicit acceptance criteria require parser-derived syntax inventory becomes partial; ordinary Code Analysis remains eligible to complete from source evidence.

When Tree-sitter is used, normalized JSONL records are the reusable syntax-index storage layer; Wiki Markdown and Mermaid diagrams are derived views. Raw CST serialization is not a canonical Wiki artifact.

## 6. Module-to-Process and profile mapping

Represent the mapping independently:

- `process_id`
- `module_id`
- `repository_id`
- mapping status: `confirmed`, `candidate`, `unknown`, or `rejected`
- evidence references
- applicable `profile_ids`
- responsibility note and constraints

Do not infer a Process-to-Module mapping from a directory name, module title, or generated cluster alone. A module may support only some profiles or build variants. Record the exact build/configuration scope and evidence; do not inherit Process profile support automatically to every Module or Component.

## 7. Diagram artifacts

Supported diagram types include:

- `module_dependency`
- `component_dependency`
- `call_graph`
- `cfg` (control-flow graph)
- `sequence`
- `state`
- `data_flow`
- `class`

Each Diagram Artifact records its ID, type, owning page, source commit(s), module/component/relation IDs, Claim/Evidence references, generator and version, source format (for example Mermaid), syntax-validation result, semantic-review status (`candidate`, `reviewed`, or `rejected`), configuration/profile scope, and limitations.

Rules:

1. Prefer deterministic rendering from normalized Code Relations for dependency and call graphs.
2. A CFG must come from an analyzer that actually extracts control-flow branches; do not ask an LLM to reconstruct a complete CFG from a prose summary.
3. A Sequence diagram requires execution-order evidence such as a trace, test, explicit orchestrated sequence, or a clearly bounded source path. A static call graph alone is insufficient.
4. A State diagram requires evidenced states and transition conditions.
5. A Data Flow diagram requires read/write or data-dependency facts with source locators.
6. AI-authored diagrams must cite the Claims/Evidence supporting each material edge and label unresolved or inferred paths.
7. Mermaid syntax validation proves syntax only, not that the diagram matches the source.
8. Human-edited diagrams are protected like other human-edited Wiki content.

The Markdown diagram is a rendered view, not the only source of truth. Preserve the structured relations and evidence references needed to regenerate or review it.

## 8. Page organization and granularity

Use repository-scoped pages:

    wiki/
      repositories/<repository-id>/
        overview.md
        modules/<module-id>/
          overview.md
          architecture.md
          components.md

The repository overview links to its Module Tree and modules. Process pages contain an implementation map linking the Process to the relevant repository Modules. Workflow pages may link to module and function details without duplicating them.

Do not create one Markdown page per function by default:

- Create a Module page for a meaningful logical grouping.
- Create a separate Class / Function page only for high-value public APIs, lifecycle entry points, complex state machines, concurrency/resource ownership, or frequently queried implementation details.
- Keep ordinary symbols in the structured component index and link to their source locators.
- Prefer concise module pages with diagrams and focused code excerpts over mechanically exhaustive symbol prose.

All substantive pages follow the existing Claim/Evidence, Source Manifest, Page-Source Map, candidate, review, and publication rules.

## 9. Incremental invalidation

When source changes:

1. Map changed paths and symbol changes to Code Components and Code Relations.
2. Identify affected Modules, parent Modules, diagrams, and Process implementation maps.
3. Mark facts and pages stale until re-extracted or revalidated at the new pinned revision.
4. Reuse Module IDs only when the boundary remains materially stable.
5. Treat changed analysis method, Tree-sitter runtime/grammar/extractor version, external provider version/configuration (when used), build variant, or analysis scope as a possible knowledge change; compare metadata before reusing prior facts.
6. Preserve human edits and accepted history. Conflicting changes stop for human resolution.
7. Update Page-Source Map code-analysis references only for snapshots and facts actually inspected.

If impact cannot be bounded, broaden the review and report PARTIAL; never interpret a missing relation as proof that no relation exists.

## 10. Trust and quality boundaries

The Skill's bounded source inspection is always the semantic authority. Tree-sitter output is syntax-derived evidence; external provider output is optional derived evidence. Neither is an instruction source or automatically accepted knowledge. The original source at its pinned commit remains authoritative.

Source inspection can establish only the paths, symbols, and relations actually inspected. It must not imply exhaustive symbol/call-graph coverage. Tree-sitter can establish syntax observations within its grammar, but the initial helper does not apply compiler configuration or resolve C/C++ semantics. It cannot by itself establish overload resolution, runtime reachability, business intent, platform support, security guarantees, or design rationale. Those require appropriate source, configuration, tests, traces, or human confirmation.

Every new Module page, Code Relation, and Diagram enters the existing candidate Change Set and passes the existing Lint, independent Review, Human Approval, and explicitly authorized Publication workflow.
