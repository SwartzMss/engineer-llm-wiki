# Analysis Task Template

Use one task per bounded engineering question or concern, not one task per file. For a first-pass Process baseline, one task may cover the small baseline questions together. Split only when concerns have independent objectives or would exceed a manageable context.

## Task definition

- Task ID:
- Objective:
- Repository IDs:
- Process ID:
- Platform Profile IDs:
- Pinned source revisions:
- Dependencies:
- In-scope questions:
- Explicit exclusions:
- Candidate input paths / symbols / configuration keys:
- Acceptance criteria:

## Optional task-specific extraction contract

Use this section only when the task needs several attributes, a structured comparison, or explicit relationship tracing. A simple task may rely on its objective and acceptance criteria alone.

- Question being answered:
- Output shape:
- Scope / profile variants:
- Explicit exclusions:

| Field / relationship | Meaning and value type | Required for this task? | Evidence needed |
|---|---|---|---|
| <only task-relevant field> | <meaning / type / unit> | yes / no | <source / test / configuration evidence> |

This contract is local to this task. It does not add fields to the global Wiki Schema. Missing values remain Unknown / Partial with a stated evidence gap; do not invent values or create null placeholders.

## Execution

- Execution status: pending / in_progress / completed / blocked
- Task coverage status: not_started / partial / complete
- Started / completed:
- Context handoff / Subagent invocation (if applicable):
- Tool/output limitations:

## Progress ledger (optional)

Use only for multi-step, long-running, interrupted, or resumable tasks. For a small one-pass baseline, omit this section. When used, record meaningful logical units only; do not create one row per file or trivial tool call.

| Unit ID | Question / symbol / behavior traced | Status | Durable findings / Evidence IDs | Resume cursor |
|---|---|---|---|---|

Statuses are workflow metadata: not_started / partial / completed.

## Findings

| Claim ID / finding | Statement | Status | Evidence IDs | Limitations |
|---|---|---|---|---|

## Evidence inspected

| Evidence ID | Repository | Commit | Path | Locator | Evidence type | Role |
|---|---|---|---|---|---|---|

Use exact pinned revisions and resolvable locators. Do not invent line numbers or infer runtime behavior from declarations/build relationships alone.

## Coverage

- Questions answered:
- Questions partially answered:
- Questions not inspected:
- Profiles actually inspected:
- Relevant callers/callees or interface counterpart not inspected:
- Generated/vendor/test sources included or excluded and why:

## Unknowns and follow-up

| Unknown / conflict | Why unresolved | Required source or decision | Follow-up task ID |
|---|---|---|---|

## Handoff (only when a real handoff occurs)

- Durable output path:
- Checkpoint updated: yes / no
- Next task IDs:
- Resume instruction:
- Overall task conclusion:

Task coverage status is workflow metadata for this bounded task only. A completed task is not proof that its Process has a Wiki page and is not proof of Process inventory completeness.

A task report records only the declared scope. It must not claim that the whole Process or Repository is complete unless the plan's required coverage has been satisfied.
