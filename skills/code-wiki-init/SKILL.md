---
name: code-wiki-init
description: Initialize a source repository and destination Code Wiki by recording repository identity, exact source revisions, applicable instructions, and a lightweight navigation snapshot.
---

# code-wiki-init

## Goal

Prepare a safe, reproducible source snapshot and an empty or existing Wiki workspace. Init is lightweight setup, not a substantive source-understanding stage.

## Normative references

Follow docs/skill-contracts.md, docs/wiki-schema.md, docs/claim-evidence-model.md, docs/state-machine.md, docs/failure-handling.md, docs/language-policy.md, and docs/wiki-maintenance.md. Use references/source-manifest-template.md, references/page-source-map-template.md, and references/init-report-template.md.

## Inputs

Required:
- Source repository/workspace.
- Destination Wiki repository/worktree.
- Permission to read source and write to the designated Wiki workspace.

Optional:
- Repository display name or canonical remote.
- Additional source repositories or submodules.
- Prior Source Manifest and Wiki inventory for reinitialization.

## Preconditions

- Confirm source and Wiki workspaces are distinct authorized locations.
- Inspect Git status before any write; do not overwrite uncommitted user changes.
- If a prior Manifest exists, preserve it and compare rather than silently replacing it.
- Confirm the source revision to inspect.

## Procedure

1. Identify the source repository root, canonical remote when available, current full commit SHA, branch, and working-tree state.
2. Read root and applicable parent AGENTS.md instructions.
3. Discover relevant submodules and record expected pinned SHA, actual checkout SHA, and status. Do not require submodules when the repository does not use them.
4. Record relevant nested AGENTS.md files and read them before analyzing their scope.
5. Record inaccessible, uninitialized, permission-denied, and mismatched source locations.
6. Create a schema-version-3 Source Manifest with repository identities, exact commits, working-tree status, and instruction-file inventory. The Manifest is the sole structured repository inventory; do not create a separate Repository Inventory Page.
7. Record a compact Repository Discovery Snapshot in the Initialization Report: only likely entry points, major build/configuration files, public interfaces, maintained docs, and tests that are useful navigation hints. Do not make behavioral claims during Init.
8. Create or update the Wiki skeleton and index. Index only existing pages; do not create empty pages for every directory, module, or symbol.
9. Create or update the destination-root AGENTS.md maintenance section. Preserve existing human instructions and record the package locator/revision.
10. Initialize wiki/log.md only if absent; never replace existing history. Record the observed init event in the authorized workspace.

## Outputs

- Schema-version-3 Source Manifest (canonical repository identity and pinned-revision inventory).
- Repository Discovery Snapshot bound to exact commits and working-tree state.
- Wiki skeleton, index, destination AGENTS.md, and append-only log.
- Initialization Report with scope, skipped/inaccessible paths, limitations, and open questions.

## Acceptance checks

- Every in-scope repository has an exact full commit SHA and honest checkout state.
- Submodule expected and actual commits are compared when applicable.
- Applicable AGENTS.md files are read or explicitly marked inaccessible/not found.
- Discovery hints are concise, useful, and bound to the inspected revision; they are not treated as implementation evidence.
- No domain-specific architecture, platform, process, or relationship inventory is required.
- No unsupported architecture Claim is created during Init.
- No secrets are copied into the Wiki.
- Existing Wiki history, human instructions, and accepted knowledge are preserved.

## Failure behavior

Continue independent repositories where safe. Return PARTIAL when an in-scope repository is inaccessible or skipped. Return BLOCKED for an unsafe or inconsistent source snapshot. Never report incomplete source inventory as PASS.

## Safety

Do not change source code, submodule pins, repository configuration, or Git remotes. Do not delete or replace existing Wiki history. Do not commit, push, create a PR, or merge without explicit authorization.
