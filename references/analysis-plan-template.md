# Analysis Plan Template

Use one compact plan per Ingest run. The Source Manifest is the authoritative Process inventory and delivery-disposition record. This plan is only the work registry for tasks in the Change Set's declared scope.

## Metadata

- Plan ID:
- Run ID:
- Change ID:
- Source Manifest path / schema version / digest:
- Wiki base commit:
- Created at:

## Task registry

List only tasks that must be performed in the declared Change Set scope. Do not copy the full Manifest Process inventory, out-of-scope Processes, or `process_coverage_scope` into this file.

| Order | Task ID | Process IDs | Objective | Repository IDs / pinned commits | Profile IDs | Depends on | Acceptance criteria | Status | Output refs / optional Task Record / next action |
|---|---|---|---|---|---|---|---|---|---|

Task status is one of `pending`, `in_progress`, `complete`, `partial`, or `blocked`:

- `pending`: not started.
- `in_progress`: currently being executed.
- `complete`: acceptance criteria are met and findings are persisted in canonical pages and Claim/Evidence records.
- `partial`: some verified work is saved, but acceptance criteria remain incomplete; record the next action.
- `blocked`: a prerequisite prevents safe continuation; record the blocker and required action.

## Rules

- The default first-pass plan has one baseline task per in-scope Process planned for documentation. Split only for materially distinct concerns or when a task becomes too large.
- A task may cover multiple Processes only when the objective and evidence genuinely overlap.
- Every deferred Process must reference a real task ID in this registry. An omission request is not approval; only a human decision can set `intentionally_omitted` in the Manifest.
- Completed tasks do not require separate Task Reports. Store completed findings in Process/Module pages and Claim/Evidence records, then link those outputs here.
- Use `references/analysis-task-template.md` only for a complex task-specific extraction contract or a partial/blocked/interrupted Task Record that contains information not already represented in canonical outputs.
- The Analysis Plan does not determine Process delivery completion. The Manifest `wiki_coverage` and LINT-015 do.
- LINT-015 reads scope from the Change Set and enumerates every Manifest Process directly. The Lint Report contains the per-Process coverage table and selected-scope / manifest-wide results.
