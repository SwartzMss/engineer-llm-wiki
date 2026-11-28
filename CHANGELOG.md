# Changelog

## Unreleased

- Generalize the active product scope for arbitrary software repositories: no fixed language, framework, OS, platform, deployment topology, repository count, Process taxonomy, or complete System Wiki requirement. Keep multi-repository, submodule, and configuration-variant handling conditional on the actual source scope; retain earlier domain-specific ADRs only as history.

- Standardize the current quality workflow on same-context AI Review; remove active requirements for isolated Subagent review, fresh reviewer contexts, and second conversations. Human approval and explicit publication authorization remain separate.
- Rename the Review execution contract and task template to AI Review terminology; align Skills, gates, escalation policy, report templates, and Wiki-local instructions.
- Keep snapshot binding mandatory, prefer commit-backed candidates when available, and retain patch-backed recovery as a fallback.
- Strengthen synthetic recovery validation with a separate Case B target and automated checks that corrupted bindings are rejected without changing its registry or target.
- Clarify that publication recovery is a file/Git retry contract, not a runtime or an additional service.


- Remove obsolete synthetic examples, including the retired Code Analysis Snapshot; move recovery validation documentation under `tests/` beside its fixture generator.

- Fold bounded source investigation into Ingest and Query; remove the standalone Code Analysis Skill, model/provider contracts, and dedicated snapshot/report artifacts. Keep optional Module/Component/Relation/Diagram knowledge and record findings through ordinary Claim/Evidence and Page-Source Map entries.

- Simplify Ingest artifacts: Analysis Plan becomes the single task registry; completed findings live in Process pages and Claim/Evidence records; detailed Task Records are optional for partial or complex tasks. Task execution and coverage use one status.
- Fold the per-Process coverage inventory and selected/manifest-wide results into the Lint Report's LINT-015 section; remove the standalone Process Coverage Report template.
- Fold the Ingest run summary, gaps, and next actions into the Analysis Plan; remove the standalone Ingestion Report template and Change Set reference.
- Remove Ingest Session IDs, Checkpoints, Context Packs, Handoff Notes, and the Session resume protocol; the Analysis Plan is the sole normal continuation record, with optional Task Records for incomplete or complex work.
- Remove the Tree-sitter extractor, offline wheelhouse, installer, parser-specific schemas/artifacts, CI workflow, and tests. Built-in Code Analysis now uses bounded source inspection only; external analyzers remain future opt-in extensions.
- Keep publication progress checkpoints because they protect idempotent Git publication, not model-context lifecycle.
- Refactor Ingest into a Process-driven first pass: reuse the revision-bound Init Discovery Snapshot, default to one baseline task per Process, and make deep Code Analysis opt-in by need.
- Refactor Wiki Schema into a minimal core knowledge layer, optional question-driven extensions, and separate provenance/workflow records.
- Add Task-Specific Extraction Contracts so Ingest derives only the fields and relations required by each engineering question; add explicit criteria for promoting reusable Schema Extensions.
- Make Process, Module, Interface, Workflow, System, and Platform Profile templates lightweight outlines rather than field-completion checklists.
- Make Claim / Evidence and Page-Source Map fields conditional where appropriate; keep source identity, Claim-Evidence traceability, Source Manifest v2, LINT-015, and approval gates strict.
- Allow Query to perform bounded read-only source inspection when accepted Wiki knowledge is insufficient and pinned source access is available.

- Add repository-scoped Module / Code Component / Code Relation / Diagram knowledge beneath the existing Process-centric model, without changing Process as the primary system-knowledge entity.
- Add a Skill-first Code Analysis workflow for repository-scoped Module, Component, Relation, and evidence-backed diagram knowledge. The built-in method is bounded source inspection; external analyzers remain separate future opt-in extensions.

- Clarify the first-use lifecycle: Init bootstraps inventory, Ingest performs substantive source analysis and Process Wiki generation, and Integrate is conditional on cross-Process System synthesis.
- Define versioned snapshot-binding bundles, portable registry references, integrity/reconstruction checks, and independent gate verification/archival; bind Change Set, Review, and Human Decision to the same record digest.
- Define publication plans and durable progress/authorization records with write-ahead commit identities, checked target updates, idempotent retry, and receipt-gated visibility for new publications.
- Apply explicit candidate-only/no-Review boundaries before gate steps in Ingest, Integrate, and Update, including direct and nested invocation.
- Add reproducible synthetic recovery fixtures and record fresh-context, altered-patch, interruption/retry, visibility, and preservation checks.
- Add a destination Wiki AGENTS.md entry with portable package provenance and self-contained read-only query guidance; preserve existing human instructions.
- Define synchronized index summaries, status-aware navigation, contextual cross-links, and append-only operation events without mutating frozen review snapshots.
- Add explicit Query → Update capture using original evidence and the existing quality/publication gates, including when source revisions are unchanged; keep ordinary queries read-only and query logging opt-in.
- Extend Init, Ingest, Integrate, Query, Update, Lint, and Review contracts and templates for the maintenance loop.
- Clarify explicitly requested stage boundaries and exact external bindings for uncommitted candidates, with frozen reports and publication metadata kept separate from reviewed knowledge.


- Refactor Ingest into repository discovery, bounded Analysis Tasks, targeted source reading, and canonical Process / Claim / Evidence outputs.
- Add bounded source-reading rules and a reusable Analysis Task template without introducing a runtime, database, AST extractor, or token-counting service.
- Update Process Integration to consume durable task results first and re-read source only for targeted validation or unresolved cross-boundary questions.
- Define optional host-native Subagent delegation for independent Ingest tasks while preserving the mandatory isolated Review gate.

## v0.1.0

- Establish a Process-centric, multi-repository Code LLM Wiki.
- Define QNX, Android, and Linux-TBOX as the first-phase Platform Profiles.
- Bind deployment context to Platform Profile instead of creating an unrestricted OS/product matrix.
- Define separate System-level and Process-level knowledge and Repository ↔ Process many-to-many mapping.
- Add explicit Process-to-Profile applicability records.
- Add atomic Claim-Evidence mapping and Page-Source Map for source provenance and incremental impact analysis.
- Define separate Claim, Evidence, Page, Change Set, Review, Human Decision, and Publication state domains.
- Define Lint → automatically delegated independent Review Subagent → Human Review → explicitly authorized Publication gates.
- Bind human approval to the exact candidate diff/Wiki revision and relevant Source Manifest/source revisions; define approval invalidation.
- Define automatic host-native Subagent delegation, fresh-context isolation, read-only review, snapshot-bound reports, and blocked behavior when delegation is unavailable. No manual reviewer-handoff or same-context fallback.
- Define failure handling for partial repository failures, commit mismatches, inaccessible sources, evidence conflicts, review failures, human edits, stale claims, and sensitive data.
- Add Change Set, Init, Ingestion, Integration, Update, Lint, Independent Review, Independent Review Subagent Task, Human Review Summary, Human Decision, Repository, Claim, Evidence, Page-Source Map, Interface, Workflow, Platform Profile, and Architecture Decision templates.
- Include optional CMake Graphviz DOT as build-dependency evidence; defer AST extraction.
- Provide portable Skill/Prompt workflows without a custom TypeScript runtime.
- Define English Skill instructions and Simplified Chinese as the default generated Wiki/report language, preserving source identifiers and machine-readable metadata.
- Real business repository end-to-end POC remains out of scope for Phase 0.
