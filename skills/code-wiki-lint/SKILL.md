---
name: code-wiki-lint
description: Validate Code Wiki structure, repository provenance, Claim-Evidence records, Page-Source Map, links, relationships, and workflow state.
---

# code-wiki-lint

## Goal

Perform a deterministic structural and provenance audit of a candidate Code Wiki. Validate what the candidate declares and references; do not require a fixed set of entity types or pages.

## Normative references

Follow docs/skill-contracts.md, docs/independent-review-execution.md, docs/wiki-schema.md, docs/question-driven-extraction.md, docs/claim-evidence-model.md, docs/state-machine.md, docs/quality-gate.md, docs/human-escalation-policy.md, docs/failure-handling.md, and docs/language-policy.md. Use references/lint-report-template.md.

Follow Code Analysis contracts only when the candidate contains Code Analysis artifacts. Follow docs/wiki-maintenance.md for administrative-file validation.

## Inputs

- Candidate Wiki tree and base revision.
- Source Manifest with repository IDs and pinned commits.
- Claim-Evidence records.
- Page-Source Map.
- Change Set and declared repository scope.
- Pinned source repositories or source locator access when available.

Missing required inputs make affected checks FAIL or NOT RUN/PARTIAL according to whether the missing input is a schema violation or an unavailable capability.

## Checks

### 1. Repository provenance

- Source Manifest exists and conforms to the current schema.
- Every referenced repository ID resolves.
- Every source revision is a full commit SHA and matches the inspected revision.
- Submodule paths and pins match the inspected superproject state when submodules are used.
- Dirty, mismatched, uninitialized, or inaccessible source states are disclosed.
- Applicable AGENTS.md inventory is recorded where Init performed it.
- No credentials, tokens, private keys, or sensitive payloads are copied.

### 2. Page and metadata integrity

- Every substantive page has stable ID, title, type, content status, owning Change Set, and source revisions as required by docs/wiki-schema.md.
- Optional entity types are validated only when present.
- Do not require Process, System, Profile, Module, Interface, Workflow, or Diagram pages.
- No empty placeholder sections or unsupported entity references.
- IDs are unique and all declared references resolve.

### 3. Claim-Evidence integrity

- Every material factual Claim is atomic, scoped, and has a valid status.
- Every non-unknown material Claim has one or more Evidence references.
- Evidence identifies repository, full commit, path, locator, evidence type, and status.
- Evidence supports the exact wording of the Claim.
- Inferred Claims expose reasoning and relevant assumptions.
- Unknown Claims identify the missing evidence or unresolved question.
- Stale or contradicted Claims are not presented as current facts.

### 4. Page-Source Map and incremental update

- Every substantive page has one matching Page-Source Map entry.
- Page ID/path/type/content status and Claim IDs match.
- Source refs identify repositories, full commits, paths, and relevant Evidence IDs actually used.
- Dependencies are included only when known and inspected.
- Stale evidence propagates to affected Claims and pages.
- Approval binding matches the candidate diff, Wiki revision, Manifest, and relevant source revisions.

### 5. Relationships and optional entities

- Every relationship has resolvable endpoints, explicit type/direction, evidence, and status.
- Relationship semantics are not conflated (for example build dependency vs runtime dependency).
- Optional Module, Component, Process, System, Interface, Workflow, Profile, and Diagram artifacts are validated when present, but their absence is never a failure.
- No runtime behavior is inferred from directory names, build graphs, or symbol names alone.

### 6. Links, navigation, and state

- Internal Markdown links resolve.
- Index covers substantive pages once with working links, summaries, and accurate candidate/accepted/published status.
- No broken or orphaned high-value pages.
- Change, Review, Human Decision, and Publication states follow docs/state-machine.md.
- Wiki-local AGENTS.md, index, log, package provenance, and snapshot-isolation rules follow docs/wiki-maintenance.md.
- Query-capture scope and evidence are validated when applicable.

### 7. Sensitive data

- Scan candidate content and excerpts for credentials, private keys, tokens, personal data, and sensitive payloads.
- Redacted evidence keeps the locator but not the secret value.

## Result semantics

- PASS: all required checks ran and passed for the declared repository/change scope.
- FAIL: a deterministic check found a schema, provenance, evidence, link, or state violation.
- PARTIAL: required source or validation capability was unavailable, or the declared scope was only partially inspected.
- NOT RUN: a check was not executed; explain why and whether it blocks progression.

Do not infer repository completeness from the number of pages or entities. Completeness is relative to the declared task and acceptance criteria, not exhaustive enumeration of all code.

## Outputs

- Lint Report with check-by-check results and exact findings.
- Explicit NOT RUN / PARTIAL checks and their impact.
- Recommendation: PASS / FAIL / PARTIAL.

Lint is read-only and does not approve or publish the candidate.
