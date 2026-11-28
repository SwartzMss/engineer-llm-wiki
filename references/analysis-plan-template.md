# Analysis Plan Template

Use one compact Analysis Plan per Ingest run. It is the task registry, run summary, and normal continuation record.

## Metadata

- Change ID:
- Selected Profile IDs:
- Source IDs / immutable Revision IDs:

## Task registry

Create only tasks needed for the requested knowledge objectives and their Source / Profile scope. Do not create one task per Source or Profile by default. A first-pass Ingest normally uses one task for the requested knowledge objective; a task may cover multiple Sources and Profiles. Split only for independent objectives, materially different acceptance criteria, or when scope is too large.

| Order | Task ID | Profile ID(s) | Source IDs / immutable Revision IDs | Objective | Source scope / candidate units | Depends on | Acceptance criteria | Status | Output refs / next action |
|---|---|---|---|---|---|---|---|---|

Task status: pending / in_progress / complete / partial / blocked.

## Run summary

- Started / completed:
- Sources inspected / skipped:
- Targeted discovery refreshes and reasons:
- Pages created / updated:
- Claims / Evidence created or updated:

### Gaps and next actions

| Source / Task | Gap or blocker | Impact | Next action |
|---|---|---|---|

### Proposed next action

Keep concise. Derive task counts from the registry. The Analysis Plan owns task definitions, statuses, gaps, and continuation actions. The Source Manifest owns Source identity and immutable revisions; canonical pages and Claim/Evidence records own findings; the Lint Report owns deterministic gate results.

## Rules

- Do not create one task per Source, Profile, directory, file, function, or optional topic.
- Completed findings live in canonical Wiki pages and Claim/Evidence records; link those outputs here.
- Do not create a Detailed Task Record for routine tasks or simply because the Analysis Plan contains multiple tasks. Use references/analysis-task-template.md only when a complex task-specific extraction contract or partial/blocked/interrupted findings cannot be represented adequately in this Plan and canonical Wiki outputs.
- Record the Profile IDs actually applied to the run and each task. Do not record Profiles merely considered and rejected.
- Profile IDs are descriptive run scope, not new fields in the canonical Wiki Schema.
- The Analysis Plan is not a checklist of all possible domain entities or engineering concerns.
