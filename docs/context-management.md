# Bounded Ingest Context

## 1. Purpose

Keep repository analysis accurate and manageable by limiting each task to a concrete engineering question and the smallest useful source scope. This document defines source-reading and task-reporting rules only; it does not define Session lifecycle, context handoff, or a recovery runtime.

The objective is not to fit an entire repository into one model context. It is to produce complete, evidence-backed knowledge for the declared Process scope while making unfinished work visible.

## 2. Concepts

- **Init Discovery Snapshot:** revision-bound navigation hints embedded in the Init Report, including candidate paths and Process/Profile mappings. It is not behavioral evidence.
- **Analysis Plan:** the compact work order for the declared Process scope.
- **Analysis Task:** one bounded engineering question or concern with explicit acceptance criteria.
- **Task Report:** the durable result of a task, including findings, exact evidence, unknowns, coverage, limitations, and follow-up work.

Tasks are not files, classes, or arbitrary line ranges. Do not create one task per file. A first-pass Process baseline normally uses one task per Process; split only when concerns have independent objectives or exceed a manageable scope.

## 3. Discovery ownership and reuse

Init owns initial repository discovery and records a concise Repository Discovery Snapshot in the Initialization Report.

Ingest reuses that Snapshot:

1. Verify repository identity, working-tree state, submodule pins, and exact pinned full commit SHA against the Source Manifest and Init Report.
2. Reuse candidate paths and mappings only when repository identity, path, full commit, and clean working-tree state match.
3. Read applicable AGENTS.md instructions using the recorded paths; do not recursively rediscover the same instruction files.
4. If the Snapshot is missing, incomplete, or stale but the checkout is clean and pinned, refresh only the affected Repository/Process scope.
5. Record targeted refreshes and their reasons in the Ingestion Report. Do not rebuild a repository-wide path inventory when valid Init data exists.
6. A dirty tracked worktree blocks source analysis for that repository because its content cannot be bound to the pinned commit.

File names, directory names, build targets, comments, AGENTS.md descriptions, and Snapshot entries are navigation hints, not proof of runtime behavior or platform support. Material Claims still require exact source Evidence.

## 4. Source-reading policy

For each Analysis Task:

1. Start from a concrete question and search for the relevant symbol, API, configuration key, message type, registration point, or entry point.
2. Read the smallest useful logical source units: implementation, declaration/type, necessary caller/callee context, configuration, and tests as needed.
3. Expand to another file only when current evidence identifies a dependency needed to answer the task.
4. Follow call paths only as far as required by the task's acceptance criteria. Record unresolved callbacks, function pointers, virtual dispatch, dynamic loading, macros, or generated-code boundaries as limitations when they cannot be resolved.
5. For large files, read targeted line ranges or logical function/class sections. Do not repeatedly dump full files or repositories.
6. Bound tool output. If output is truncated, inspect the exact missing range; never treat truncated output as complete evidence.
7. Record exact repository-relative paths, line ranges or stable symbols, repository IDs, and pinned commits while inspecting. Do not reconstruct locators from memory at the end.
8. Avoid rereading a source range already inspected in the same task unless a contradiction, missing context, or revision change requires it.
9. Stop when acceptance criteria are met. If a separate question emerges, create a focused follow-up task instead of silently broadening the current one.

Do not impose a universal maximum file count or token count. If a task repeatedly expands or spans independent concerns, split it into smaller tasks.

CMake Graphviz DOT remains optional build-dependency evidence under docs/architecture.md. It does not replace source inspection and cannot prove runtime dependencies, IPC, startup order, or call flow.

## 5. Analysis planning and task execution

Create one compact Analysis Plan before deep source reading. Reconcile every Manifest Process exactly once and keep the Change Set coverage scope explicit.

For a first-pass Ingest, create one baseline task per in-scope Process by default. Establish responsibility/boundary, implementing repositories, evident entry point, known Profile applicability, and material unknowns. The AI derives these baseline questions; a user prompt is not required.

Add separate tasks only for materially distinct concerns, explicit user scope, or work that would exceed a manageable context. Task definitions include Process/Repository/Profile scope, pinned revisions, objective, candidate inputs, exclusions, dependencies, and acceptance criteria. Add task-specific extraction fields only when structured attributes or relationship tracing are genuinely useful.

Execute one bounded task at a time unless the host supports genuinely isolated Subagents and the tasks are independent. Subagent workers receive an exact task packet, pinned revisions, allowed scope, evidence requirements, and read-only boundaries. The orchestrator validates returned evidence and reconciles findings before canonical Wiki writes. Do not let concurrent workers overwrite the same page or metadata file.

A task is complete only when its acceptance criteria are addressed, material findings are linked to evidence at the pinned commit, locators resolve, unknowns and limitations are explicit, and its Task Report is saved.

## 6. Interruption and continuation

If execution stops before the declared scope is complete:

1. Save a partial Task Report containing verified findings, exact Evidence locators, inspected scope, unresolved questions, and the next concrete action.
2. Mark the task coverage partial and execution status blocked unless the remaining work can safely continue in the current run.
3. Record unfinished tasks and the next action in the Ingestion Report. Do not claim Process completion.
4. On a later invocation, revalidate the Source Manifest revisions and Wiki base/candidate revision, then read only the relevant Analysis Plan and Task Reports.
5. Continue incomplete tasks and reuse completed reports only when their source revisions and evidence remain valid. Do not repeat completed work without a reason.

Task Reports and the Ingestion Report are the only Ingest continuation records. Do not create Session IDs, Checkpoints, Context Packs, Handoff Notes, or a separate resume protocol.

## 7. Process integration

Process integration consumes the Analysis Plan, Task Reports, Claim/Evidence records, Init Discovery Snapshot, Source Manifest, and relevant Page-Source Map entries. Re-read source only for targeted validation or unresolved cross-boundary questions.

Do not rebuild a Repository Map when Init mappings remain valid. Do not treat task completion as Process delivery completion.

## 8. Coverage and state boundaries

Task execution and task coverage statuses are workflow metadata. They must not be conflated with Claim, Evidence, Change Set, Review, Human Decision, or Publication states.

A completed task does not prove that its Process has a canonical page or that Process inventory coverage is complete. Manifest wiki_coverage, Page-Source Map, and LINT-015 remain authoritative for Process delivery completeness.
