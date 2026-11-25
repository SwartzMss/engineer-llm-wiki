# Optional External Code Analysis Provider Contract

## 1. Status and purpose

Status: extension point only; not required by the current Skill-first workflow.

The Code Analysis Skill is the orchestrator and semantic authority. It may use the optional first-party Tree-sitter C/C++ syntax helper; this helper is not an external Provider. No CodeWiki installation, MCP server, database, graph service, Clang AST, or target-project build is required.

This document defines the compatibility boundary for a future external provider. It is not an instruction to install, launch, or invoke one. CodeWiki 2.x is a candidate for future evaluation, not an active runtime dependency or a required adapter in this iteration.

## 2. When a provider may be used

An external provider may be considered only when:
- the user explicitly requests it; or
- a concrete analysis task demonstrates that structured extraction would materially improve coverage or reliability; and
- the provider is already available or its installation/invocation has been explicitly authorized.

The source-first Skill remains the default and fallback. Provider output supplements source inspection; it never replaces the original source as the evidence authority.

No workflow may require a provider merely to create a Module Tree, selected Component inventory, evidence-backed relation set, Module page, or supported diagram.

## 3. Provider-neutral input contract

A future adapter receives:
- stable repository_id;
- exact pinned full source commit SHA;
- repository root and explicitly allowed path scope;
- excluded/generated/vendor/build paths;
- optional Platform Profile and build/configuration context;
- prior accepted analysis snapshot for comparison, if available;
- candidate Change Set location for normalized output.

The adapter must not analyze a different checkout, expand the allowed scope, or treat uncommitted local modifications as facts from the pinned commit.

## 4. Provider-neutral output contract

Normalize provider output into the same Code Analysis Snapshot used by source-first analysis. At minimum retain:
- provider name, exact version/revision, adapter version, effective configuration digest and actual invocation mode;
- source repository ID, full source commit and analyzed path scope;
- canonical Component and Module IDs plus provider-native IDs as optional aliases;
- typed Code Relations with endpoint resolution status and source locators where available;
- coverage, unsupported paths/languages, diagnostics, unresolved items and known blind spots;
- raw artifact checksums and exact record locators when raw artifacts are retained.

Do not equate a provider component count with complete source coverage. Do not infer runtime behavior, business responsibility, Process boundaries, platform support, execution order, or security properties from a static graph alone.

A generic dependency edge must remain depends_on. A calls relation requires call-site and target-resolution evidence. If a provider's serialized output drops call-site or resolution metadata, it cannot support a verified calls edge without separate source inspection.

## 5. Persistence and provenance

Persist required raw artifacts and the normalized snapshot inside:

    wiki/_meta/changes/<change-id>/code-analysis/<repository-id>/

Do not retain only temporary workspace paths. Record checksums, exact source commit, provider version, adapter version, effective configuration, and artifact record locators. An immutable accepted snapshot must never be overwritten in place.

Provider output is derived evidence. Re-open the original source at the pinned commit before promoting material facts to verified Claims or publishing diagrams. If provider provenance or source locators cannot be established, keep the affected facts candidate/unknown.

## 6. Failure and fallback

- Provider absent or not selected: expected; run source-first Skill analysis without penalty.
- Provider invocation fails: fall back to bounded source inspection where possible; record only the affected provider enhancement as unavailable.
- Commit mismatch, corrupt artifact, incompatible schema, or missing provenance: reject the affected provider artifact; do not discard independently verified source findings.
- Unsupported syntax, unresolved symbols, or excluded paths: preserve diagnostics and unknowns; never synthesize missing relations.
- Temporary provider session expires: re-run only if the provider-specific artifacts are genuinely needed; never cite vanished paths.

## 7. Future CodeWiki evaluation

If CodeWiki 2.x is evaluated in a later change:
- compare its Module grouping, component metadata, and relation semantics against source-first results on a representative repository;
- verify exact output paths, source locators, call-site/target-resolution retention, coverage reporting, and incremental invalidation behavior for the pinned release;
- keep CLI and MCP as optional invocation choices, not Wiki runtime requirements;
- do not adopt CodeWiki-generated Markdown as the canonical Wiki without reconciling it to this repository's schema, Simplified Chinese policy, Claim/Evidence model, and quality gates.

No CodeWiki CLI command, MCP tool, session lifecycle, or output schema is assumed by this contract.
