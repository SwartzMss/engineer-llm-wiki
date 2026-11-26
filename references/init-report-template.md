# Initialization Report

## Run metadata

- Run ID:
- Timestamp:
- System ID:
- Source superproject path:
- Superproject full commit:
- Wiki destination/base commit:
- Outcome: PASS / PARTIAL / BLOCKED / FAIL

## Repository inventory

| Repository ID | Path | Expected commit | Checked-out commit | Checkout status | Working-tree status | AGENTS.md paths / status |
|---|---|---|---|---|---|---|

## Process inventory discovery

- Discovery status: complete / partial / blocked
- Inspected repository IDs (include superproject):
- Uninspected repository IDs:
- Discovery limitations:
- Manifest-wide Process inventory may be treated as complete: yes / no

A complete discovery status requires inspection of the superproject and every repository declared in the Source Manifest at the pinned revisions. Otherwise the Manifest must retain partial/blocked status and list exact gaps.

## Repository-to-Process mapping

| Repository ID | Process ID | Mapping status | Evidence refs | Notes |
|---|---|---|---|---|

## Process-to-Profile mapping

| Process ID | Profile ID | Support status | Evidence refs | Constraints |
|---|---|---|---|---|

## Repository Discovery Snapshot (reusable by Ingest)

This section is the lightweight navigation handoff from Init to Ingest. Bind every row to the repository's full commit and working-tree state in the Repository inventory above. Record only useful candidates; this is not an exhaustive file index or a claim that the candidate implements a runtime behavior.

| Repository ID | Process ID(s) | Kind | Candidate path / symbol | Why it is relevant | Status | Evidence / locator (if inspected) |
|---|---|---|---|---|---|---|

Allowed kinds include entry_point, service_definition, build_target, startup_configuration, deployment_artifact, public_interface, maintained_documentation, and test. Use candidate/path_verified/unavailable status honestly; path_verified confirms only that the path or symbol was located, not what it does at runtime. A path/name/build target is a discovery hint; behavioral Claims still require source Evidence during Ingest.

Snapshot reuse rule: Ingest may automatically reuse a repository's candidate paths only when repository identity, path, full commit, and a clean working-tree state match. Record working-tree status as clean, dirty-tracked, untracked-only, or unknown. A dirty tracked worktree blocks analysis for that repository because its content cannot be bound to the pinned commit. If status is unknown or the Snapshot is partial, recheck status and refresh only the affected scope; do not invalidate unrelated repositories unnecessarily. Untracked files are not committed evidence.

## Skipped / inaccessible scope

| Repository / path | Reason | Impact | Recovery action |
|---|---|---|---|

## Open questions

List process boundaries, profile support, deployment context, and ownership decisions that require human confirmation.

## Generated artifacts

- Source Manifest:
- Wiki skeleton:
- Page-Source Map:
- Initialization report path (includes the reusable Repository Discovery Snapshot):
- Destination AGENTS.md section and preserved existing instructions:
- Full workflow package locator/revision or dirty snapshot provenance:
- Index coverage and published/candidate navigation:
- Query logging policy:
- Log init event ID and persistence location:

## Result

Explain why the run is PASS / PARTIAL / BLOCKED / FAIL. An inventory with inaccessible or uninitialized in-scope repositories cannot be represented as complete PASS.
