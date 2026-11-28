# Bounded Ingest Context

## 1. Purpose

Bound source reading to a concrete engineering question and the smallest useful source scope. This document defines discovery reuse, task execution, and continuation; it does not define a Session lifecycle or recovery runtime.

## 2. Sources of truth

- **Init Discovery Snapshot:** revision-bound navigation hints in the Init Report. It is not behavioral evidence.
- **Analysis Plan:** the single task registry for one Ingest run, including task scope, acceptance criteria, status, output references, and next action.
- **Canonical knowledge:** completed findings live in Repository pages, justified optional entity pages, and Claim/Evidence records.
- **Detailed Task Record:** optional. Create it only for partial/blocked/interrupted work or when a complex task needs a task-specific extraction contract or supplemental analysis record.

Tasks are bounded engineering questions, not one file or one class each. A first-pass Ingest normally uses one baseline task per selected repository. When a question spans repositories, add a bounded synthesis task to the same Analysis Plan; do not create a separate workflow stage. Split only for independent concerns or when one task becomes too large.

## 3. Discovery ownership and reuse

Init owns initial repository discovery and records a concise Repository Discovery Snapshot in the Initialization Report. Ingest reuses that Snapshot:

1. Verify repository identity, working-tree state, submodule pins, and exact full commit SHA against the Source Manifest and Init Report.
2. Reuse candidate paths only when repository identity, path, full commit, and clean tracked working-tree state match.
3. Read applicable AGENTS.md files using recorded paths; do not recursively rediscover the same instruction files.
4. If the Snapshot is missing, incomplete, or stale, refresh only the affected repository/scope and record why.
5. Do not rebuild a repository-wide path inventory when valid Init data exists.
6. A dirty tracked worktree blocks evidence analysis for that repository. Untracked files must be excluded or confirmed irrelevant.

Snapshot entries, filenames, directory names, build targets, and comments are navigation hints, not proof of runtime behavior or platform support.

## 4. Source-reading policy

For each task:

1. Start from its objective and acceptance criteria; search for relevant symbols, APIs, configuration keys, registrations, callers, and tests.
2. Read the smallest useful logical units: implementation, declaration/type, necessary caller/callee context, configuration, and tests as needed.
3. Expand only when current evidence shows another file is required to satisfy the task.
4. Follow call paths only as far as the task requires. Record unresolved callbacks, function pointers, virtual dispatch, macros, dynamic loading, or generated-code boundaries as limitations.
5. Use targeted line ranges or logical functions for large files. If output is truncated, inspect the exact missing range; never cite truncated output as complete evidence.
6. Record exact paths, line ranges/stable symbols, repository IDs, and pinned commits while inspecting.
7. Avoid rereading the same range unless a contradiction, missing context, or revision change requires it.
8. Stop when acceptance criteria are met. Create a follow-up task rather than silently broadening scope.

Do not impose a universal file-count or token-count limit. Split tasks when their scope becomes unmanageable.

## 5. Planning and task completion

Create one compact Analysis Plan before deep source reading. It lists only tasks in the declared repository scope; the Source Manifest remains the authoritative repository identity and revision record.

Each task records an objective, Repository scope, pinned revisions, dependencies, exclusions, acceptance criteria, one status (`pending`, `in_progress`, `complete`, `partial`, or `blocked`), and output references / next action. Add a task-specific extraction contract only when several fields, a comparison, or relationship tracing genuinely needs one.

A task is `complete` only when its acceptance criteria are met and its findings are persisted in canonical repository/Module pages and Claim/Evidence records. A completed task does not require a separate Task Record. Update the Analysis Plan with the output references.

Create a Detailed Task Record only when verified findings or unresolved work are not yet represented in canonical outputs, the task is partial/blocked/interrupted, or supplemental task detail is genuinely useful. Do not create a Task Record merely to repeat Claim/Evidence or page content.

## 6. Interruption and continuation

If execution stops before completion:

1. Update the task's Plan status to `partial` or `blocked` and record the exact next action.
2. Save a partial Task Record only when the Plan and canonical outputs cannot preserve the verified findings, inspected scope, or unresolved details needed to continue safely.
3. Record incomplete task IDs, gaps, and the next action in the Analysis Plan run summary.
4. On a later invocation, revalidate Source Manifest revisions and the Wiki base/candidate revision, then read the Analysis Plan and only the relevant optional Task Records.
5. Reuse completed tasks only when their source revisions and output references remain valid.

The Analysis Plan is the sole normal continuation record and run summary. Optional Task Records supplement it only when necessary; no Session IDs, Checkpoints, Context Packs, Handoff Notes, or separate resume protocol are used.

## 7. Multi-repository tasks

Cross-repository analysis is part of Ingest, not a separate Skill or workflow stage. Add a synthesis task to the existing Analysis Plan only when the user's objective requires it. The task names the participating repositories, pinned commits, relevant pages, and specific relationships or questions to verify. Reuse canonical repository pages and Claim/Evidence; re-read only the source ranges needed to validate cross-boundary findings. Verify both sides of a relationship where possible and preserve unresolved endpoints, conflicts, and missing repositories as explicit limitations. Read optional Task Records only when they contain partial or supplemental findings not yet represented in canonical knowledge.

## 8. Coverage and state boundaries

Task status is workflow metadata. It is not Claim, Evidence, Change Set, Review, Human Decision, or Publication status.

A completed task means its declared acceptance criteria were met; it does not claim exhaustive repository coverage.
