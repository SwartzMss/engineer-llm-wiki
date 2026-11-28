# Architecture

## 1. Design objective

Engineering LLM Wiki is a Skill-first framework for building and maintaining evidence-grounded engineering knowledge from multiple kinds of source material.

The architecture separates three concerns:

- **Wiki Core**: shared knowledge lifecycle, provenance, review, and publication governance.
- **Source Adapters**: source identity, revision resolution, structural extraction, and source-native locators.
- **Knowledge Profiles**: domain interpretation, question selection, optional concepts, and task-specific extraction guidance.

The central rule is:

> Source Adapters answer **how to read and locate a source**. Knowledge Profiles answer **what engineering knowledge to understand and extract**. Wiki Core answers **how to preserve, review, update, and publish that knowledge**.

These are independent dimensions, not a one-to-one pipeline. One source can support multiple Knowledge Profiles; one Profile can use code, files, documents, media, and other supported sources as evidence.

## 2. Architecture overview

```text
                         Source Inputs
          +----------------+-------------------+
          |                |                   |
     Git Repository   Files / Documents / Media   Other Sources
          |                |                         |
          v                v                         v
      Git Adapter      Source Adapters           Other Adapters
          |                |                   |
          +----------------+-------------------+
                           |
                    Source Snapshot
                  + native locators
                           |
                           v
Question / Task --> Knowledge Profile
                           |
                  Task-specific questions
                  and extraction contract
                           |
                           v
                         Ingest
                           |
                           v
                        Wiki Core
      +--------------------+----------------------+
      |                    |                      |
    Pages              Claims / Evidence     Source Manifest
      |                    |                      |
      +--------------------+----------------------+
                           |
                    Page-Source Map
                           |
                     Change Sets
                           |
                           v
                 Lint -> AI Review
                           |
                    Human Approval
                           |
                  Explicit Publication
                           |
                           v
                    Accepted Wiki

             Query (read-only) / Update (incremental)
```

The diagram describes the target architecture. It does not imply that every Adapter or Profile is already implemented; current capability status is in section 10.

## 3. Wiki Core

Wiki Core owns the capabilities that should behave consistently regardless of source format or knowledge domain.

| Core responsibility | Contract |
|---|---|
| Knowledge pages | Human-readable explanations organized around useful questions and scopes |
| Claims | Atomic, scoped, reviewable statements |
| Evidence | Exact source revision and source-native locator supporting, qualifying, or contradicting a Claim |
| Source Manifest | Registry of logical sources and the immutable revisions selected for analysis |
| Page-Source Map | Reverse index from pages / Claims to their supporting source Evidence |
| Change Sets | Candidate knowledge changes, affected scope, and snapshot binding |
| Query | Read accepted knowledge and return evidence-backed answers; read-only by default |
| Update | Revalidate affected knowledge and create a candidate change |
| Quality gate | Deterministic checks followed by the configured AI Review stage |
| Governance | Human approval and explicit publication remain separate decisions |

Core must not depend on Git-specific fields such as branch names or commit paths, nor format-specific fields such as parser block IDs or rendered page coordinates. It stores or references source-neutral identity and treats the locator payload as source-native data interpreted by the responsible Adapter.

Core does not require a fixed entity taxonomy. One-off findings remain on relevant pages or in task-local extraction records. A shared schema extension requires stable semantics, repeated use or a real machine-readable consumer, and defined evidence and migration rules.

## 4. Source Adapters

A Source Adapter encapsulates how one source family is identified, versioned, read, and located. Its required and optional logical operations, locator-resolution rules, and Skill lifecycle mapping are defined in [Source Model and Adapter Contract](source-model.md#9-source-adapter-operation-contract). These are conceptual responsibilities, not a required API or runtime.

Its responsibilities are:

1. Identify a logical source and its stable identity.
2. Resolve an immutable source revision or snapshot.
3. Read only the authorized source scope.
4. Extract or expose the structural units needed for bounded analysis.
5. Provide exact, reproducible source-native locators.
6. Report inaccessible content, extraction warnings, unsupported structures, and partial results.
7. Preserve parser / extractor provenance when tools are used.

An Adapter does not decide whether a paragraph is a Requirement, a code file is a Component, or a diagram represents a runtime interaction. That interpretation belongs to a Knowledge Profile and must remain evidence-backed.

### Adapter families

| Adapter | Source identity / revision | Example locators | Status |
|---|---|---|---|
| Git Repository | Repository identity + full commit SHA | Repository path, line range, symbol, config key | Implemented |
| File / document source | Logical source identity + immutable revision or exact content digest | Structural path, section / block, table coordinates, rendered page / region, embedded asset reference | Planned |
| Media / diagram asset | Asset identity + exact asset digest and parent-source relationship | Asset region, bounding box, visible label / element | Planned |
| Other sources | Adapter-defined stable identity and immutable revision | Adapter-defined native locator | Future extension |

This table is an architectural direction, not a format list or implementation commitment. No file-format allowlist, preferred parser, or fixed source taxonomy is defined at this stage. Add an Adapter only when a real workflow needs it.

### Parser and extractor boundary

A parser is an implementation detail inside an Adapter, not a Wiki Core dependency. An Adapter may use a parser, direct package inspection, a command-line tool, or a multimodal model where appropriate. Its output must retain the original source identity and locator.

- Parsers must be replaceable.
- Parser output is derived extraction data, not the authoritative source.
- Parser version, configuration, extraction snapshot, and warnings are recorded when they affect reproducibility.
- Unsupported or partially extracted content must remain visible as a limitation.
- No parser, AST engine, compiler, external analyzer, or binary dependency is mandatory for every installation.

## 5. Knowledge Profiles

A Knowledge Profile defines how to reason about a class of engineering questions. It may specify:

- Typical first-pass questions and useful explanatory perspectives.
- Optional domain concepts and relationship semantics.
- Evidence interpretation rules and common ambiguity traps.
- Task-specific extraction guidance and acceptance criteria.
- Optional page organization conventions when they improve navigation.

A Profile is not a mandatory checklist. It must not require every listed entity, field, or page on every run. The actual question and source evidence determine what is created.

### Profile guidance and execution status

Each Profile has its own reusable instruction document under `profiles/`. The shared selection, composition, activation, and lifecycle rules live in [Knowledge Profile Contract](knowledge-profiles.md).

| Profile ID | Guidance | Primary concern | Current status |
|---|---|---|---|
| `code` | [Code Knowledge Profile](../profiles/code.md) | What software does and how important paths are implemented | Executable through shared Ingest / Lint and Code-specific Query / Update with Git Adapter |
| `spec-design` | [Spec / Design Knowledge Profile](../profiles/spec-design.md) | What a system is required or intended to do and under which constraints | Executable through shared Ingest / Lint when Git-backed source units are readable and locatable; Query / Update remain Code-specific |
| `architecture-synthesis` | [Architecture Synthesis Profile](../profiles/architecture-synthesis.md) | How evidence from different sources and perspectives relates | Executable within shared Ingest / Lint for supported Git-backed Sources and selected domain Profiles |

A Profile document is a reasoning instruction, not a parser, schema, or source Adapter. The shared Ingest and Lint Skills load the selected Profile set based on the knowledge objective. Source type does not select the Profile, and Profile selection does not provide missing Adapter capability. Query and Update remain Code-specific at present.

Profiles share the same Core Claim / Evidence and lifecycle model. They do not create separate Wiki engines, manifests, review systems, or publication workflows.

## 6. Unified Ingest and cross-source synthesis

Ingest is the only substantive knowledge-production stage:

1. Resolve the requested source scope and immutable revisions through the applicable Adapters.
2. Understand the user's question and select the smallest useful Profile set.
3. Derive a task-local extraction contract only when multiple attributes, comparisons, or relationships require one.
4. Inspect the relevant source units and evidence; begin with the overall purpose and main path.
5. Create atomic Claims, exact Evidence, and useful Wiki pages.
6. When multiple sources or Profiles are involved, synthesize their supported views and record conflicts or gaps.
7. Update the Source Manifest and Page-Source Map for the sources actually inspected.
8. Produce a candidate Change Set for the shared quality gate.

There is no separate mandatory Integrate stage. Cross-source synthesis is part of Ingest because it is a reasoning task over already resolved sources, not a separate source lifecycle.

### Design intent versus implementation

Design documents and source code may describe different kinds of truth:

- A Requirement or Design Claim records what is specified or intended.
- An implementation Claim records what the inspected code actually does.
- A test Claim records what a specific test or test result demonstrates.

Do not collapse these into one Claim or assume one automatically overrides another. When they disagree, preserve both source perspectives, record the contradiction and applicability scope, and request human resolution when the conflict affects a decision.

## 7. Evidence and source traceability

Every material factual statement must be traceable to an immutable source revision and an exact locator that can be reopened by the corresponding Adapter.

The common Evidence envelope is source-neutral:

- Evidence ID.
- Source ID and immutable revision reference.
- Locator type and source-native locator.
- Evidence type and status.
- Relationship to the Claim: supports, qualifies, or contradicts.
- Optional extraction provenance and a short, safe excerpt.

The locator payload is interpreted by its Adapter. Examples include Git line ranges, structural paths, block or table coordinates, rendered regions, or media asset regions.

A filename, title, page number alone, branch name, parser-generated block ID outside its extraction snapshot, or unpinned URL is not sufficient provenance. Use the exact source revision and preserve uncertainty where locator continuity cannot be proven.

Wiki workspaces serialize Source Manifest v4, Evidence v2, and Page-Source Map v2 using source-neutral Source IDs, Revision IDs, and Adapter-defined Locators. The Git Adapter supplies full commit SHAs and Git-native locator payloads. This is the only supported storage generation; older or mismatched generations are rejected rather than migrated.

## 8. Unified workflow and state boundaries

```text
Init -> Ingest -> Lint (Deterministic Checks -> AI Review)
     -> Human Approval -> Explicit Publication

Query  : read-only by default
Update : revalidate changed sources and affected knowledge, then use the same gates
```

- Init is a lightweight bootstrap, not deep knowledge extraction.
- Ingest creates substantive candidate knowledge.
- Lint is the single quality-check entry point. Deterministic PASS is required before the configured AI Review stage.
- AI Review PASS is not human approval.
- Human approval binds to the exact candidate and relevant source revisions.
- Publication requires separate explicit authorization.
- Update preserves accepted history and human edits; changed sources invalidate affected Evidence / Claims until revalidated.

Current execution semantics remain governed by the existing state machine, Skill contracts, snapshot binding, failure handling, and publication recovery documents.

## 9. Constraints and non-goals

The architecture does not require:

- RAG, embeddings, vector databases, a document-chat application, or a hosted retrieval service.
- A custom server, CLI runtime, orchestration service, or MCP server.
- AST, Tree-sitter, Clang AST, compiler execution, or a precomputed code index.
- A predefined file-format allowlist or one fixed parser / extraction tool.
- A large Universal Schema or exhaustive entity inventory.
- A separate Integrate Skill or mandatory multi-source workflow.
- Automatic conflict resolution, human approval, or publication.

## 10. Current implementation boundary

This architecture defines one canonical source-neutral storage contract. The shared Ingest / Lint routes now execute the documented Profiles over readable, locatable Git-backed Sources; non-Git Source Adapters and generalized Query / Update routes remain unimplemented.

| Area | Current state |
|---|---|
| Wiki Core lifecycle and quality governance | Implemented for the current Git-backed workflow |
| Source-neutral Source Manifest v4 / Evidence v2 / Page-Source Map v2 | Implemented as the only supported storage generation |
| Git Source Adapter | Implemented |
| Code Knowledge Profile | Implemented through shared Ingest / Lint and Code-specific Query / Update; Git Adapter is the only executable source path |
| Spec / Design Profile | Executable through shared Ingest / Lint for Git-backed source units the host can read and locate; Query / Update remain Code-specific |
| Architecture Synthesis Profile | Executable inside shared Ingest / Lint for supported Git-backed Sources and selected domain Profiles |
| Independent non-Git Source Adapters | Not implemented |
| Cross-source Ingest involving non-Git sources | Not implemented |

Implementation roadmap:

1. **Validate the current Git workflow** — use one real repository to record reproducible Init, Ingest, Wiki-only Query, source-assisted Query, Lint / AI Review, human approval, and explicit publication results. Documents tracked inside that repository are content of the same Git Source; this does not provide independent external-document source tracking.
2. **Validate incremental maintenance** — use a later source revision to verify changed-path impact mapping, Evidence / Claim / Page staleness and revalidation, human-edit preservation, approval invalidation, and safe publication recovery.
3. **Add external document support when justified by real use cases** — implement a format-agnostic Document Source Adapter and decide whether to extend the Spec / Design Profile or add a broader Engineering Document Profile. Do not preselect a file-format allowlist or parser before representative sources are available.
4. **Validate code + design understanding** — use the shared Ingest with `code`, `spec-design`, and `architecture-synthesis` over code and design materials tracked in Git, keeping design intent and observed implementation as distinct evidence perspectives. Extend the same workflow to independent document Sources only after a non-Git Adapter is implemented.

This is a capability sequence, not a commitment to migrate or retire a separate Spec repository. The current Source Adapter is still Git only; independent non-Git document ingestion and non-Code Query / Update remain unavailable.
