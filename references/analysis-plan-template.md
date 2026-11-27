# Analysis Plan Template

Use one compact Analysis Plan per Ingest run. It is the sole task registry and run-level execution summary. The Source Manifest remains authoritative for Process inventory and delivery dispositions; the Change Set remains authoritative for source revisions, Wiki base, and Process coverage scope.

## Metadata

- Change ID:

## Task registry

List only tasks that must be performed in the Change Set's declared scope. Do not copy the full Manifest Process inventory or `process_coverage_scope` into this file.

| Order | Task ID | Process IDs | Objective | Repository IDs / pinned commits | Profile IDs | Depends on | Acceptance criteria | Status | Output refs / next action |
|---|---|---|---|---|---|---|---|---|---|

Task status is one of `pending`, `in_progress`, `complete`, `partial`, or `blocked`:

- `pending`: not started.
- `in_progress`: currently being executed.
- `complete`: acceptance criteria are met and findings are persisted in canonical pages and Claim/Evidence records.
- `partial`: some verified work is saved, but acceptance criteria remain incomplete; record the next action.
- `blocked`: a prerequisite prevents safe continuation; record the blocker and required action.

## Run summary

- Started / completed:
- Repositories inspected / skipped:
- Targeted discovery refreshes and reasons:
- Process pages created / updated:
- Claims / Evidence created or updated:

### Gaps and next actions

| Affected Process / Repository / Task | Gap or blocker | Impact | Next action |
|---|---|---|---|

### Proposed next action

Keep this summary concise. The Change Set is authoritative for the run outcome; do not duplicate it here. Derive task counts from the registry; do not maintain duplicate counts. The Analysis Plan owns task definitions, statuses, gaps, and continuation actions. The Source Manifest owns Process inventory and `wiki_coverage`; Process/Module pages and Claim/Evidence records own findings; the Lint Report owns LINT-015 and gate results.

## Rules

- The default first-pass plan has one baseline task per in-scope Process planned for documentation. Split only for materially distinct concerns or when a task becomes too large.
- A task may cover multiple Processes only when the objective and evidence genuinely overlap.
- Every deferred Process must reference a real task ID in this registry. An omission request is not approval; only a human decision can set `intentionally_omitted` in the Manifest.
- Completed findings live in Process/Module pages and Claim/Evidence records; link those outputs here. Do not create a separate completion report.
- Use `references/analysis-task-template.md` only for a complex task-specific extraction contract or a partial/blocked/interrupted Task Record containing information not already represented in canonical outputs.
- The Analysis Plan does not determine Process delivery completion. The Manifest `wiki_coverage` and LINT-015 do.
- LINT-015 reads scope from the Change Set and enumerates every Manifest Process directly. The Lint Report contains the per-Process coverage table and selected-scope / manifest-wide results.
