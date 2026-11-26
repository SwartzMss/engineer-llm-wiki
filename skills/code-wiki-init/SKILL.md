---
name: code-wiki-init
description: Initialize a Code LLM Wiki from a source superproject containing multiple Git repositories or submodules. Inventory repositories, AGENTS.md files, pinned commits, Repository/Process mappings, and phase-one Platform Profiles.
---

# code-wiki-init

## Goal

Create the initial source inventory and Wiki skeleton for a multi-repository software system. Init is a bootstrap/inventory operation, not the substantive knowledge-generation stage: it does not perform deep implementation analysis or write Process architecture claims. The first substantive source analysis and Process Wiki generation happen in Ingest.

## Normative references

Follow docs/skill-contracts.md, docs/wiki-schema.md, docs/question-driven-extraction.md, docs/claim-evidence-model.md, docs/state-machine.md, docs/failure-handling.md, and docs/language-policy.md. Use references/source-manifest-template.md, references/repository-template.md, references/page-source-map-template.md, and references/init-report-template.md.

Follow docs/process-coverage.md for the Process inventory and Wiki delivery disposition. Follow docs/wiki-maintenance.md for the destination entry point, navigation, and log. Use references/wiki-agents-template.md, references/wiki-index-template.md, and references/wiki-log-template.md.

## Inputs

Required:
- Source superproject path/workspace.
- Destination Engineering Wiki repository/worktree.
- Permission to read the source workspace and write to the designated Wiki workspace.

Optional:
- System name/ID.
- Explicitly confirmed process and profile mappings.
- Prior Source Manifest and Wiki inventory for reinitialization.

## Preconditions

- Confirm the source root and Wiki destination are distinct authorized workspaces.
- Inspect Git status before any write; do not overwrite uncommitted user changes.
- If a previous manifest exists, preserve it and compare rather than silently replacing it.
- Confirm which source revision is intended. A submodule mismatch blocks ingestion for that repository.

## Procedure

1. Inspect superproject root, Git status, current full commit SHA, and .gitmodules.
2. Read top-level AGENTS.md and applicable parent instructions.
3. Enumerate submodules and record path, repository identity when available, expected pinned SHA, actual checkout SHA, and checkout status.
4. Discover AGENTS.md files in each accessible repository and read them before analyzing that repository.
5. Record inaccessible, uninitialized, permission-denied, and mismatched repositories explicitly.
6. Identify candidate processes from executable entry points, service definitions, init/service configuration, build targets, documentation, and explicit project metadata.

For each inspected repository, record a compact set of candidate navigation paths in the Initialization Report: relevant entry points/service definitions, build or startup configuration, deployment artifacts, public interfaces, maintained documentation, and tests. Record only useful candidates, not an exhaustive file listing. These are discovery hints, not verified implementation claims.
7. Create Repository-to-Process mappings with status confirmed/candidate/unknown/rejected and evidence refs. Do not equate repository = process.
8. Create Process-to-Platform Profile mappings separately with support status supported_verified/present_unverified/unsupported_verified/unknown.
9. Ask the human only where a materially ambiguous mapping cannot be resolved from source evidence. Preserve unresolved mappings as Unknown until answered.
10. Register only qnx, android, and linux-tbox. QNX/Android deployment context remains unknown unless confirmed.
11. Create a schema-version-2 Source Manifest from references/source-manifest-template.md. Pin full commit SHAs for the superproject and every repository. Set process_inventory.discovery_status from actual inspection; list the superproject and every repository as inspected or uninspected, with explicit limitations. Every Process entry, including candidate or not-yet-mapped Processes, MUST include `wiki_coverage.status: pending` with all disposition references null. Do not infer that a Process is intentionally omitted because no page exists during Init.
12. Create the Wiki skeleton from docs/wiki-schema.md and its index. Index only existing substantive pages, with summaries and explicit page/change status; state when published knowledge is empty. Do not create substantive architecture pages or verified Claims during inventory. After Init has produced the Manifest and Wiki skeleton, continue with Ingest for actual source analysis; do not rerun Init before every Ingest task.
13. Create or propose a managed Code LLM Wiki section in the destination-root AGENTS.md. Preserve existing content and record any conflicts. Include self-contained query rules, actual artifact paths, query_logging disabled by default unless an existing authorized policy says otherwise, and a reproducible full-package locator/revision. Do not substitute the source repository's AGENTS.md for this destination entry point.
14. Initialize log.md without replacing existing history. Create an initialization report recording scope, successful/failed/skipped repositories, mapping confidence, maintenance artifacts, and open questions; append an observed init event in the authorized workspace. Do not invent earlier events.

## Outputs

- Source Manifest with an explicit pending Wiki coverage disposition for every declared Process.
- Repository inventory with checkout status and AGENTS.md inventory; create repository pages using references/repository-template.md when they add durable value.
- Repository Discovery Snapshot embedded in the Initialization Report, bound to each repository's identity, path, pinned commit, and working-tree state.
- Repository-to-Process mapping table.
- Process-to-Profile applicability table.
- Wiki directory skeleton and index.
- Destination-root AGENTS.md maintenance section and package provenance.
- Append-only operation log and init event.
- Initialization report and open questions.

## Acceptance checks

- Every accessible/checked-out repository has its exact full commit recorded.
- Submodule expected and actual commits are compared.
- AGENTS.md files are inventoried and read or explicitly marked inaccessible.
- Repository and Process are modeled separately.
- Every declared Process has a stable ID, candidate/confirmed mapping state, and schema-version-2 `wiki_coverage` initialized to `pending`.
- Report inaccessible or uninspected repositories and unresolved Process candidates; do not claim a complete Process inventory when source discovery is partial.
- Record only a concise set of candidate navigation paths in the Init Report; bind them to the exact repository revisions and working-tree states, and label them as hints rather than behavioral evidence.
- Set process_inventory.discovery_status to complete only when the superproject and every declared repository were inspected at their pinned revisions; otherwise use partial/blocked and list exact gaps.
- Profile applicability is attached to Process, not blindly inherited from Repository.
- No unsupported process/profile relationship or architecture Claim is asserted.
- No secrets are copied into the Wiki.
- The destination entry point, index, and log resolve; existing human instructions/history are preserved, and no candidate is listed as published.

## Failure behavior

Follow docs/failure-handling.md. Continue independent repositories where safe, but return PARTIAL when any in-scope repository is skipped/inaccessible. Return BLOCKED for an unsafe or inconsistent source snapshot. Never report incomplete inventory as PASS.

## Safety

Do not change source code, submodule pins, repository configuration, or Git remotes. Do not delete or replace existing Wiki history. Do not commit, push, create a PR, or merge without explicit authorization.
