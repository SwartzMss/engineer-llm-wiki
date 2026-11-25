# Changelog

## Unreleased

- Add repository-scoped Module / Code Component / Code Relation / Diagram knowledge beneath the existing Process-centric model, without changing Process as the primary system-knowledge entity.
- Add a Skill-first Code Analysis workflow with mandatory Tree-sitter C/C++ syntax extraction using pinned prebuilt wheels whenever C/C++ source is in scope; no target-project compile, Clang AST, or MCP service.
- Persist normalized Component/Relation/Evidence JSONL artifacts, parser provenance, checksums, and diagnostics in candidate snapshots; require a successful parser preflight for C/C++ and reserve Skill-only inspection for non-C/C++ scopes.
- Harden the Tree-sitter extractor's snapshot/artifact references, declaration-versus-definition semantics, unresolved include handling, same-line call-site identity, and atomic output; add Linux/Windows CI coverage.
- Make the pinned Tree-sitter Runtime and C/C++ Grammars a fail-fast prerequisite for C/C++ Code Analysis; validate exact package versions and block rather than silently falling back when dependencies are unavailable.
- Add parser-aware Snapshot/Report templates and Update/Lint rules; keep CodeWiki CLI/MCP and external analyzers as separate future opt-in extensions.
- Define versioned snapshot-binding bundles, portable registry references, integrity/reconstruction checks, and cross-session recovery/archival; bind Change Set, Review, and Human Decision to the same record digest.
- Define publication plans and durable progress/authorization records with write-ahead commit identities, checked target updates, idempotent retry, and receipt-gated visibility for new publications.
- Apply explicit candidate-only/no-Review boundaries before gate steps in Ingest, Integrate, and Update, including direct and nested invocation.
- Add reproducible synthetic recovery fixtures and record fresh-context, altered-patch, interruption/retry, visibility, and preservation checks.
- Add a destination Wiki AGENTS.md entry with portable package provenance and self-contained read-only query guidance; preserve existing human instructions.
- Define synchronized index summaries, status-aware navigation, contextual cross-links, and append-only operation events without mutating frozen review snapshots.
- Add explicit Query → Update capture using original evidence and the existing quality/publication gates, including when source revisions are unchanged; keep ordinary queries read-only and query logging opt-in.
- Extend Init, Ingest, Integrate, Query, Update, Lint, and Review contracts and templates for the maintenance loop.
- Clarify explicitly requested stage boundaries and exact external bindings for uncommitted candidates, with frozen reports and publication metadata kept separate from reviewed knowledge.

- Add sequential Session Handoff/Resume for Ingest with logical-unit checkpoints, versioned session metadata, Handoff Notes, and minimal Context Packs; no Subagent or custom runtime is required.

- Refactor Ingest into repository discovery, bounded Analysis Tasks, targeted source reading, Task Reports, and Checkpoint/Resume.
- Add context-management rules and reusable Analysis Task / Checkpoint templates without introducing a runtime, database, AST extractor, or token-counting service.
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
- Define automatic host-native Subagent delegation, fresh-context isolation, read-only review, snapshot-bound reports, and blocked behavior when delegation is unavailable. No manual-session or same-context fallback.
- Define failure handling for partial repository failures, commit mismatches, inaccessible sources, evidence conflicts, review failures, human edits, stale claims, and sensitive data.
- Add Change Set, Init, Ingestion, Integration, Update, Lint, Independent Review, Independent Review Subagent Task, Human Review Summary, Human Decision, Repository, Claim, Evidence, Page-Source Map, Interface, Workflow, Platform Profile, and Architecture Decision templates.
- Include optional CMake Graphviz DOT as build-dependency evidence; defer AST extraction.
- Provide portable Skill/Prompt workflows without a custom TypeScript runtime.
- Define English Skill instructions and Simplified Chinese as the default generated Wiki/report language, preserving source identifiers and machine-readable metadata.
- Real business repository end-to-end POC remains out of scope for Phase 0.
