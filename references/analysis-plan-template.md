# Analysis Plan Template

Use one compact plan per Ingest run. The plan is the explicit work order for the declared Process inventory; it is not a substitute for per-task reports. For a first-pass baseline, create one task per in-scope Process by default. Add separate tasks only for materially distinct concerns that cannot be handled safely in that baseline task.

## Metadata

- Plan ID:
- Run ID:
- Change ID:
- Source Manifest path / schema version / digest:
- Wiki base commit:
- Created at:
- Process coverage scope: full_manifest / selected_processes
- Selected Process IDs (empty only for full_manifest):
- Out-of-scope reason (required for selected_processes):

## 1. Process inventory reconciliation

Include every Process ID from the Source Manifest exactly once. Do not build this table only from discovered pages or only from the selected repository.

| Process ID | Lifecycle status | Repository mapping status / repositories | Current wiki_coverage.status | In scope? | Planned action | Primary Process page | Analysis Task IDs | Acceptance / disposition evidence |
|---|---|---|---|---|---|---|---|---|

Rules:
- \`full_manifest\`: every Manifest Process is in scope.
- \`selected_processes\`: list the selected Process IDs explicitly. Every other Manifest Process remains visible as out of scope with the exact out-of-scope reason; do not imply it was analyzed.
- Planned action is one of \`document\`, \`request_omission_decision\`, \`defer_with_follow_up\`, or \`out_of_scope\`.
- Every in-scope Process must have a planned disposition. A Process planned for documentation must have at least one bounded Analysis Task and a canonical overview-page path.
- An omission request is not an approved omission. Do not update the Manifest to \`intentionally_omitted\` until a human decision record explicitly approves it.
- A deferred Process needs a follow-up Analysis Task ID and remains incomplete.
- Do not infer that a Process does not exist because no page was found. Completeness is measured against the Source Manifest; Init must disclose inaccessible repositories and unresolved inventory candidates.

## 2. Analysis Tasks

Create bounded tasks using \`references/analysis-task-template.md\`. Each task must identify:
- task ID and objective;
- one or more Process IDs from the in-scope inventory;
- repository IDs and exact pinned commits;
- applicable Platform Profile IDs;
- dependencies, candidate paths/symbols/configuration, and explicit exclusions;
- acceptance criteria and expected durable output.

A task may support more than one Process only when the objective and evidence genuinely overlap. Every Process planned for documentation must be covered by at least one task whose acceptance criteria contribute to its primary page.

## 3. Execution order and dependencies

| Order | Task ID | Depends on | Process IDs | Expected output | Stop / handoff condition |
|---|---|---|---|---|---|

## 4. Completion rules

- Task completion is recorded in its Task Report and, when the run uses a Checkpoint, in that Checkpoint. A short one-pass run does not need a Checkpoint solely to record completion.
- Process delivery completion is recorded separately in the Source Manifest \`wiki_coverage\` and Process Coverage Report.
- A completed task does not automatically set a Process to \`documented\`.
- A Process is \`documented\` only after its primary page exists, declares the correct Process ID, and has a matching Page-Source Map entry.
- \`pending\` and \`deferred\` are incomplete. \`intentionally_omitted\` counts as a resolved disposition only with a resolvable human approval record.
- The plan, Change Set \`process_coverage_scope\`, and Process Coverage Report must declare the same scope.
