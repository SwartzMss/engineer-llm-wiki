---
name: code-wiki-lint
description: Validate Code LLM Wiki structure, metadata, mappings, links, Claim-Evidence records, Page-Source Map, profile scopes, state consistency, and stale references before semantic review or human approval.
---

# code-wiki-lint

## Goal

Perform a rule-driven structural and provenance audit. This Skill does not require a custom TypeScript/Python runtime. Use available file listing, search, read, and Git operations.

## Normative references

Follow docs/process-coverage.md, docs/skill-contracts.md, docs/independent-review-execution.md, docs/wiki-schema.md, docs/question-driven-extraction.md, docs/claim-evidence-model.md, docs/state-machine.md, docs/quality-gate.md, docs/human-escalation-policy.md, docs/failure-handling.md, and docs/language-policy.md. Use references/lint-report-template.md and references/process-coverage-report-template.md.

Follow docs/code-analysis-model.md and docs/code-analysis-provider.md when the candidate contains Module pages, Code Analysis snapshots, relations, or diagrams.

Follow docs/wiki-maintenance.md for maintenance-file validation. Administrative files do not require fabricated Claim/Evidence or Page-Source Map entries.

## Inputs

- Candidate Wiki tree and base revision.
- Source Manifest.
- Claim-Evidence records.
- Page-Source Map.
- Available pinned source repositories or source locator access.
- Change ID and declared review scope, including the Change Set `process_coverage_scope`, Analysis Plan, and Process Coverage Report if one was already generated. When Process inventory/pages are affected, ensure the orchestrator has generated the report; if it is missing or stale, Lint generates/refreshes it before evaluating LINT-015.

If a required input is missing, report the affected checks as FAIL or NOT RUN/PARTIAL according to whether the missing input is itself a schema violation or an unavailable capability.

## Checks

### 1. Repository and manifest

- Required manifest exists and schema is valid.
- Every in-scope repository has stable ID and full pinned commit SHA.
- Submodule paths and pins match the inspected superproject state.
- Checkout mismatch/uninitialized/inaccessible states are explicit.
- AGENTS.md inventory and read status are recorded.
- No credentials, tokens, private keys, or sensitive payloads are copied.
- Only approved phase-one profiles are used.

### 2. Mapping integrity

- Repository-to-Process mappings are explicit and many-to-many.
- Process-to-Profile mappings are separate from Repository inventory.
- Mapping status and evidence are present.
- Unsupported or unknown mappings are not represented as confirmed.
- Every referenced repository/process/profile ID resolves.

### 2.1 Process inventory completeness (LINT-015)

Run LINT-015 whenever the Source Manifest or a Process page is added, changed, removed, or when the run origin is Init / Ingest / Integrate. Before evaluating it, validate the Process Coverage Report; if absent or stale, generate/refresh it from the Manifest, Change Set scope, Analysis Plan, Process pages, omission decisions, Page-Source Map, and `process_inventory` discovery record. For unrelated changes, record PASS as not applicable with the exact scope rationale.

- Require Source Manifest schema version 2, a root process_inventory discovery record, and a wiki_coverage object on every Process entry. A legacy schema-version-1 Manifest or missing discovery/disposition fields is FAIL until explicitly migrated; never infer intentionally_omitted.
- Read process_coverage_scope from the Change Set; do not infer scope from the pages that happened to be generated. full_manifest evaluates every Manifest Process. selected_processes requires a non-empty list of IDs that all resolve plus an explicit out-of-scope reason. The Analysis Plan and Process Coverage Report must match the Change Set scope exactly.
- Enumerate the Manifest Process list first, then evaluate each entry. Do not start from existing Wiki pages; this is the reverse-coverage check.
- For documented, require the exact page_id and page_path; verify the file exists, declares type: process and the same process_id, has current candidate/accepted content status, and has exactly one matching page_type: process Page-Source Map entry. Verify the page path and ID match the Manifest and its source revisions resolve to the pinned Manifest revisions.
- For intentionally_omitted, require a non-empty reason and a resolvable Process Omission Decision record (or prior Human Decision) whose decision is omit_from_wiki / explicit approval, names the same Process ID, and matches the Manifest ID/schema version and implementing repositories' pinned source revisions. Do not require a digest of the final Manifest bytes because its decision_ref would create a circular hash. A generator assertion, empty search result, unknown mapping, or lifecycle label is not approval.
- For deferred, require a non-empty reason and a resolvable follow-up Analysis Task ID. It remains incomplete and FAILS the selected-scope completeness gate.
- For pending, fail the selected-scope completeness gate.
- In-scope Processes must have confirmed, evidence-backed Repository mappings or an explicit unresolved mapping finding; unresolved mappings make the result PARTIAL/FAIL and cannot be silently treated as complete.
- Reverse-check current Process pages: each must resolve to a Manifest Process and match its declared page ID/path. Report orphan, duplicate, or unregistered Process pages as FAIL.
- Verify every documented disposition in the selected scope is represented once in the index and Page-Source Map. LINT-006/LINT-012 remain responsible for the full map/index checks; LINT-015 ties them to each required Process inventory entry.
- Produce a Process Coverage Report with counts for all Manifest Processes. A selected-processes PASS is scoped only; any out-of-scope pending/deferred entries keep the manifest-wide result PARTIAL. Never report a selected-scope PASS as whole-System completeness.
- Full-manifest PASS additionally requires process_inventory.discovery_status: complete; inspected_repository_ids must include the superproject repository ID and every Manifest repository ID exactly once; uninspected_repository_ids must be empty; limitations must not contain unresolved discovery gaps; and all checkouts must match their pinned revisions. Inaccessible, uninitialized, mismatched, or uninspected repositories, or unresolved Process discovery, prevent a manifest-wide PASS. Completeness is relative to the declared Manifest and cannot prove that an undiscovered Process is absent.

### 3. Page metadata and schema

- Every substantive page has the common required metadata envelope from docs/wiki-schema.md and the applicable owning scope ID.
- Conditional fields (for example profile IDs, Module mappings, parser provenance, or review timestamps) are required only when the page actually uses them or the content is profile-/tool-specific.
- Process/profile pages reference valid IDs and correct scope.
- Common pages do not contain unsupported profile assumptions.
- Claim IDs and relationship IDs are unique and resolve.
- Change and approval metadata use canonical status values.
- Do not fail a page because an optional template heading, optional entity page, or unrelated domain attribute is absent. Empty placeholder fields / unsupported claims are findings.

### 4. Claim-Evidence integrity

- Every material claim has a stable ID, atomic statement, scope, and status.
- Every non-unknown material claim has one or more evidence references.
- Profile IDs are required only when a Claim or Evidence is profile-specific; omit them for platform-neutral facts.
- Evidence has repository ID, full commit SHA, path, locator, evidence type, and status.
- checked_at / last_verified_at are recommended freshness metadata; do not fail a record solely because these timestamps are omitted when exact source revision provenance is valid.
- Evidence-to-claim relation is supports/contradicts/qualifies.
- Inferred claims include reasoning; include assumptions when they affect the inference.
- Unknown claims identify evidence gaps.
- Evidence locators resolve at the pinned revision where the host can verify them.
- Validate task-specific extraction contracts against their own acceptance criteria; do not compare them to every optional global template field.
- Build graph evidence is not used as runtime/IPC/startup evidence.

### 5. Page-Source Map and incremental update

- Every substantive page has a Page-Source Map entry.
- Required Page-Source Map fields are page ID/path/type/status, Claim IDs, and inspected source refs.
- code_analysis_refs are required only when a code-detail page actually uses a Code Analysis Snapshot; depends_on_pages and review timestamps are conditional on known values.
- Claim IDs and evidence/source references match the page.
- Repository commits and changed paths are recorded at the inspected revision.
- Declared dependent pages resolve; do not invent dependencies to fill a field.
- Stale evidence propagates to affected claims/pages.
- Approval binding matches the candidate diff, Wiki revision, Source Manifest, and relevant source revisions.

### 5.1 Code Analysis integrity

When Code Analysis artifacts are in scope:

- Every snapshot references an existing Repository ID and the exact full source commit in the Source Manifest.
- Every snapshot records its analysis method, source commit, included/excluded paths, declared task scope, coverage, diagnostics, and limitations. Tree-sitter metadata and artifact paths are required only when the optional parser was actually used. A C/C++ snapshot without a parser block is valid when its analysis method is `skill_source_inspection`; parser absence is not a Lint failure. Provider ID/version/mode/configuration/artifact provenance is required only when an external provider was actually used.
- When parser artifacts are referenced, all normalized files must exist, their SHA-256 checksums must match the manifest, and each record must be bound to the snapshot's exact source commit and repository. Do not require artifacts when the parser was not selected or did not run successfully.
- When the parser ran, parser coverage, syntax errors, skipped files, unsupported languages, profile labels, and the fact that compiler configuration was not applied are explicit. When it did not run, the snapshot must not invent parser counts or artifact references.
- Tree-sitter parser artifacts are not treated as compiler-semantic facts; no call target is resolved solely from a syntactic identifier.
- Every Module belongs to one Repository in schema v1; Module IDs are stable and parent/child references resolve.
- Every Code Component ID is unique within its Repository and has a valid kind, path, symbol/signature where available, and source revision.
- Every Code Relation has valid endpoints, a declared relation type, source locator(s), resolution status, evidence references, and an analysis-snapshot reference. Provider artifact locators are required only for relations derived from external-provider artifacts.
- A `calls` relation has call-site and target-resolution evidence. Tree-sitter call-expression records alone must remain unresolved; a matching identifier is not target-resolution evidence. Generic provider `depends_on` edges are not relabeled as calls.
- Unresolved, ambiguous, external, and unsupported edges remain explicit; they are not counted as resolved calls.
- Process-to-Module mappings have evidence and explicit mapping status; Module names or directory names alone do not confirm a mapping.
- Page-Source Map code_analysis_refs resolve to the snapshot and only list IDs actually used by that page.
- Diagram edges map to Code Relations / Evidence. CFG, Sequence, State, and Data Flow diagrams use evidence capable of supporting those semantics.
- Mermaid syntax PASS is not treated as semantic validation. Human-edited diagrams are preserved.
- The default source-first workflow does not reference temporary provider workspaces. If an external provider is explicitly used, required artifacts are persisted with checksums and durable record locators before its workspace expires.
- Provider absence is not a missing capability and must not make source-first analysis NOT_RUN/PARTIAL. A selected Component inventory is explicitly relevance-scoped, not synthetic or exhaustive.

### 6. Links and consistency

- Internal Markdown links resolve.
- IDs are unique.
- No broken or orphaned high-value pages.
- Relationship types are explicit and direction is supported.
- Duplicate or contradictory claims are reported.
- Query-visible/published content does not include draft, rejected, stale, or contradicted claims as current facts.

### 7. Platform scope

- Profile IDs are qnx, android, or linux-tbox in v0.1.0.
- Linux-TBOX remains one bound profile.
- QNX/Android deployment context is not guessed.
- Unsupported profiles are not generated.
- Claims are not generalized across uninspected profiles.

### 8. Navigation, operation history, and capture

- The destination-root AGENTS.md contains actual paths, self-contained query rules, a reproducible package locator/provenance, and an explicit query logging policy. Existing human instructions are preserved; unresolved placeholders or contradictory instructions are findings.
- The selected snapshot's index covers every substantive page once with working links, summaries, scope, and accurate page/change state. Candidate/stale/history entries are distinguished from accepted/published knowledge. Missing entries and falsely trusted status fail the check.
- Related pages have meaningful contextual links. Report index-only orphan pages, missing cross-references, and important unrepresented concepts; accept an explicit standalone-page rationale rather than forcing empty pages.
- Existing log content is an unchanged prefix of the new log relative to the base snapshot. New event IDs are unique; outcomes, revisions, and report links reflect observed operations. Corrections append rather than rewrite. No future PASS/publication is pre-recorded.
- Read-only queries have no required log event when query logging is disabled. Deferred gate events outside the frozen snapshot are explicitly reported; do not require editing the candidate to log its own Lint result.
- Query capture has an authorized scope, duplication check, original evidence, candidate status, and ordinary gate bindings. Unchanged source commits do not exempt new claims from review.

### 9. Human-escalation triage

Follow docs/human-escalation-policy.md when preparing findings and the Human Review Summary.

- Separate deterministic violations from semantic uncertainties and genuine engineering decisions.
- A validly recorded unknown, candidate, ambiguous, or unresolved item is not itself a Lint failure. Check whether the uncertainty is honestly scoped and whether it violates a declared acceptance criterion.
- Do not ask a human to reconfirm parser facts, source locators, IDs, checksums, or references that passed available deterministic checks.
- Group repeated failures by root cause and identify the affected pages/Claims instead of producing duplicate confirmation requests.
- Report fixable findings for the Generation Agent to remediate; do not route them to the human reviewer.
- Mark a human decision as required only when the escalation policy's material decision criteria apply. State the decision, impact, evidence, and safe fallback.
- A required check that is unavailable remains NOT RUN and blocks the gate. It cannot be converted into a human waiver.
- Preserve all non-blocking Unknowns and limitations in the report; do not silently promote them to verified.

## Result semantics

- PASS: all required checks ran and passed.
- FAIL: a required deterministic check found an unresolved violation.
- PARTIAL: one or more checks could not execute or source coverage is incomplete.
- A correctly represented, non-blocking Unknown or unresolved relation does not by itself make Lint PARTIAL or FAIL; judge it against the declared scope and acceptance criteria.
- NOT RUN: an individual check was unavailable; this must be explained and blocks the gate when the check is required.

A required NOT RUN check cannot be treated as PASS. A PARTIAL Lint result cannot advance to independent Review or human approval.

## Output

Return the complete references/lint-report-template.md structure and Process Coverage Report: result, checks passed/failed/PARTIAL/NOT RUN, selected-scope and manifest-wide coverage, exact paths/locators, findings, limitations, and remediation.

Return the observed lint event to the orchestrator. Lint does not append the log or repair the index it is checking.

## Capability honesty

If file listing, Git revision inspection, source locator resolution, link checking, or secret scanning is unavailable, report that check as NOT RUN. Do not claim deterministic validation passed when the required operation was unavailable.

When the required Lint scope returns PASS, hand control to the orchestrator, which MUST automatically delegate the independent Review Subagent as specified in docs/independent-review-execution.md. This Skill does not ask the user to create another session and does not perform same-context semantic self-review.

LINT-015 is a mandatory reverse-coverage check, not an optional quality suggestion. A Process task marked complete cannot satisfy it without a valid Manifest disposition and corresponding page/decision references.

This Skill is a rule-driven prompt workflow, not a compiled linter. A future optional script may automate repeatable checks, but it is out of scope for v0.1.0.
