---
name: code-wiki-init
description: Initialize the currently supported Git Source Adapter and destination Wiki by recording source identity, exact revision, applicable instructions, and lightweight navigation hints.
---

# code-wiki-init

## Goal

Prepare a safe, reproducible source snapshot and an empty or existing Wiki workspace. Init is lightweight setup, not a substantive source-understanding stage.

## Normative references

Follow docs/skill-contracts.md, docs/wiki-schema.md, docs/claim-evidence-model.md, docs/state-machine.md, docs/failure-handling.md, docs/language-policy.md, and docs/wiki-maintenance.md. Use references/source-manifest-template.md, references/page-source-map-template.md, and references/init-report-template.md.

## Inputs

Required:
- Source workspace accessible through the currently implemented Git Adapter.
- Destination Wiki repository/worktree.
- Permission to read source and write to the designated Wiki workspace.

Optional:
- Source display name or canonical reference.
- Additional source repositories or submodules.
- Prior Source Manifest and Wiki inventory for reinitialization.

## Preconditions

- Confirm source and Wiki workspaces are distinct authorized locations.
- Inspect Git status before any write; do not overwrite uncommitted user changes.
- If a prior Manifest exists, preserve it and compare rather than silently replacing it.
- Before any write, validate the existing Manifest / Evidence / Page-Source Map generation. Accept only v4 / v2 / v2 or legacy v3 / legacy Evidence / v1; if mixed, stop without mutating the Wiki.
- Confirm the source revision to inspect.

## Procedure

1. Resolve the selected Source through the Git Adapter: stable Source ID, canonical reference when available, full commit SHA as immutable Revision ID, branch as informational metadata, and working-tree state.
2. Read root and applicable parent AGENTS.md instructions.
3. Discover relevant submodules and record expected pinned SHA, actual checkout SHA, and status in Git Adapter metadata. If a submodule is independently analyzed, register it as its own Source; do not require submodules when they do not contribute to the selected scope.
4. Record relevant nested AGENTS.md files and read them before analyzing their scope.
5. Record inaccessible, uninitialized, permission-denied, and mismatched source locations.
6. For a new workspace, create a schema-version-4 Source Manifest with Source IDs, Git Adapter identity, immutable Revision IDs, access state, and Git Adapter metadata. Add a revision entry for each inspected revision; retain older revisions referenced by Evidence as historical. If an existing workspace has a schema-version-3 Manifest, preserve legacy mode and do not silently rewrite it; if it already has schema version 4, preserve historical revisions, mark prior selected revisions historical when no longer in scope, and update only inspected Source entries.
7. Record a compact Source Discovery Snapshot in the Initialization Report. For the current Git Adapter, include only likely entry points, major build/configuration files, public interfaces, maintained docs, and tests that are useful navigation hints. Do not make behavioral claims during Init.
8. Create or update the Wiki skeleton and index. Keep the Page-Source Map generation aligned with the Manifest: v4 requires Map v2; legacy v3 requires Map v1. Initialize a missing map in the matching generation, preserve an existing matching map, and stop if the generations disagree rather than silently rewriting it. Index only existing pages; do not create empty pages for every directory, module, or symbol.
9. Create or update the destination-root AGENTS.md maintenance section. Preserve existing human instructions and record the package locator/revision.
10. Initialize wiki/log.md only if absent; never replace existing history. Record the observed init event in the authorized workspace.

## Outputs

- Schema-version-4 Source Manifest and Page-Source Map v2 for new workspaces, or schema-version-3 Manifest and Page-Source Map v1 in legacy compatibility mode (preserve existing records; initialize a missing Map in the matching generation).
- Source Discovery Snapshot bound to exact revisions and Adapter access / checkout state.
- Wiki skeleton, index, destination AGENTS.md, and append-only log.
- Initialization Report with scope, skipped/inaccessible paths, limitations, and open questions.

## Acceptance checks

- Every in-scope Git Source has an exact full commit SHA as Revision ID and honest access / checkout state.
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
