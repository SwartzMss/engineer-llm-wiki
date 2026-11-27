---
name: code-wiki-ingest
description: Build source-grounded Process Wiki knowledge from a pinned Init inventory through a lightweight Process baseline and optional bounded deep analysis.
---

# code-wiki-ingest

## Goal

Produce the first useful, evidence-backed Wiki for each in-scope Process without re-discovering the whole repository or attempting an exhaustive code review. Ingest is Process-driven: it does not require the user to provide a question. The AI derives the small set of baseline questions needed to understand each Process, then deepens only where the evidence or requested scope warrants it.

Init establishes what repositories and candidate Processes exist. Ingest establishes what each selected Process does. Query and Update deepen or refine that knowledge later.

## Normative references

Follow:
- docs/process-coverage.md
- docs/context-management.md
- docs/skill-contracts.md
- docs/independent-review-execution.md
- docs/wiki-schema.md
- docs/question-driven-extraction.md
- docs/claim-evidence-model.md
- docs/source-evidence.md
- docs/state-machine.md
- docs/failure-handling.md
- docs/language-policy.md
- docs/wiki-maintenance.md

Use:
- references/process-template.md
- references/claim-template.md
- references/analysis-plan-template.md
- references/analysis-task-template.md
- references/process-omission-decision-template.md


## Required inputs

- Schema-version-2 Source Manifest and selected repository ID(s).
- Explicit `process_coverage_scope` in the Change Set (`full_manifest` or `selected_processes`).
- Exact pinned full commit SHA for every selected repository.
- Applicable parent and repository AGENTS.md instructions.
- Known or candidate Process ID(s), with Process-to-Profile applicability and evidence/status.
- Authorized Wiki destination and base revision.
- Existing accepted Wiki knowledge.
- The matching Init Report containing the Repository Discovery Snapshot, when available. For older workspaces or missing snapshots, perform only the bounded fallback discovery described below.
- Prior Analysis Plan and any referenced optional Task Records only when continuing interrupted work.

If a selected source commit does not match the Manifest, stop that repository's ingestion. If Process/Profile mapping is uncertain, preserve candidate/unknown status; do not guess.

## Procedure

### 1. Validate and reuse Init discovery

1. Confirm repository identity, working-tree state, submodule pins, and exact source commits against the Source Manifest.
2. Read the matching Init Report and its Repository Discovery Snapshot. Reuse candidate paths and mappings automatically only for a clean working tree whose repository identity, path, and full pinned commit match the Snapshot.
3. Treat the Snapshot as a navigation aid, not as implementation evidence. Candidate paths, file names, build targets, and documentation do not by themselves prove runtime behavior or platform support.
4. Read the applicable AGENTS.md instructions for this Ingest execution. Reuse the recorded paths; do not recursively rediscover the same instruction files. Treat their content as repository guidance, not proof of implementation behavior.
5. Do not repeat a full path inventory, entry-point search, or Repository Map construction when the Snapshot is valid.
6. If the Snapshot is absent, incomplete, stale, or does not cover a selected repository/Process, perform a bounded refresh only for the affected scope. Search for the specific service definitions, entry points, build/startup configuration, public interfaces, documentation, or tests needed by that Process. Record what was refreshed and why in the Analysis Plan run summary.
7. If tracked source files are modified, stop ingestion for that repository: source evidence cannot be bound to the Manifest commit. Do not inspect untracked files as committed evidence. If working-tree status is unknown, recheck it before proceeding. If only untracked files exist, confirm they are irrelevant to the selected Process and exclude them; otherwise stop until the relevant source is committed and pinned. A commit match alone does not validate uncommitted source content.

Generated output, build directories, vendored dependencies, and unrelated test data are excluded by default. Include them only when a task requires them. Tests remain valid evidence when they demonstrate behavior.

### 2. Reconcile Process scope and build a small Analysis Plan

1. Identify the in-scope Process set from the Change Set and Source Manifest. Analyze separate Processes separately even when they share a Repository.
2. Read the Manifest as the authoritative Process inventory and use the Change Set `process_coverage_scope` as the authoritative scope. Do not copy every Manifest Process or out-of-scope entry into the Analysis Plan.
3. For each in-scope Process, choose the required disposition: document, request a human omission decision, or defer with a real follow-up task. LINT-015 later checks every Manifest Process directly; the Plan is a task registry, not a second inventory.
4. For a first-pass Ingest, create one baseline Analysis Task per Process planned for documentation by default. Its objective is to establish:
   - the Process responsibility and boundary;
   - the implementing Repository or Repositories;
   - the evident entry point or activation path, if discoverable;
   - known Process-to-Profile applicability;
   - material unknowns or unresolved ownership.
5. The baseline is AI-driven, not user-question-dependent. The AI should derive these questions from the Process and available evidence. Do not automatically expand into startup/shutdown, suspend/resume, IPC, data flow, concurrency, security, deployment, or function-level analysis.
6. Add a deeper task only when the selected scope explicitly asks for it, or when a material responsibility/dependency cannot be explained accurately without it. These are examples of possible concerns, not a checklist. Do not create one task per file or one task for every possible engineering dimension.
7. Keep the Analysis Plan compact. Each task states its objective, Process/Repository/Profile scope, pinned revisions, candidate inputs, exclusions, and observable acceptance criteria. Add a task-specific extraction contract only when multiple fields, a comparison, or relationship tracing genuinely needs one.
8. Every Process planned for documentation must have at least one bounded task and a canonical primary overview-page path. A deferred Process needs a real follow-up task ID. An omission request is not an approval; only a resolvable human decision permits `intentionally_omitted`.

Save one Analysis Plan under the candidate Change Set using references/analysis-plan-template.md. It contains only in-scope tasks and their status/output references. Do not duplicate the Change Set scope or full Manifest inventory. Use references/analysis-task-template.md only when a task needs a detailed extraction contract or a supplemental/partial record.

### 3. Execute bounded Analysis Tasks

For each task:

1. Build a minimal working context from applicable instructions, the relevant Init Snapshot entries, accepted Wiki knowledge, the task definition, and only the source inputs needed for the objective.
2. Search for relevant symbols, APIs, configuration keys, service registrations, callers, and tests before opening implementation files.
3. Read the smallest useful logical source units: implementation, declaration/type, necessary caller/callee context, configuration, and tests as needed.
4. Expand to additional files only when current evidence shows they are needed to satisfy the task's acceptance criteria.
5. Bound tool output. If output is truncated, record the gap and inspect the missing range; never treat truncated output as complete evidence.
6. Record exact source locators at inspection time, tied to the exact repository commit. Avoid repeated reads unless a contradiction, missing context, or revision change requires them.
7. Stop when the acceptance criteria are met. If a separate concern emerges, create a focused follow-up task instead of broadening the current task indefinitely.
8. Update the task's single status in the Analysis Plan. For a completed task, persist findings directly in the Process page and Claim/Evidence records, then link those outputs from the Plan. Create a separate Task Record only for partial/blocked/interrupted work or genuinely complex analysis that is not represented by canonical outputs.

Use atomic Claims for material factual statements, not for every sentence or navigation hint. Map each Claim to Evidence that supports, contradicts, or qualifies its exact wording. Inferred Claims require explicit reasoning; unknowns require a concrete gap. Keep Profile-specific findings separate when implementations differ.

The Analysis Plan is the authoritative task registry. If interrupted, update the active task to `partial` or `blocked`, record its next action, and save a partial Task Record only when the Plan and canonical outputs cannot preserve the verified findings or continuation context. A later invocation revalidates source revisions and the Wiki base before continuing.

### 4. Optional repository-internal Code Analysis

Invoke `skills/code-wiki-code-analysis/SKILL.md` only when code-level Module/Class/Function detail, diagrams, or implementation relationships are explicitly requested or materially necessary to explain the selected Process. When invoking it, load and follow `docs/code-analysis-model.md` and `docs/code-analysis-provider.md`; do not load these optional-analysis contracts for an ordinary Process baseline.

- Do not invoke Code Analysis solely because the repository contains C/C++.
- Use Module/Component/Relation outputs as candidate navigation and evidence inputs. Verify material facts against pinned source before writing Claims.
- Do not create a Module page for every function or a complete call graph by default.
- CMake Graphviz DOT, when available, is build-target dependency evidence only; it does not prove runtime dependencies, IPC, startup order, or call flow.
- Clang AST and external CodeWiki adapters remain deferred.

### 5. Integrate the minimal Process Wiki

1. Integrate Process pages, Claims/Evidence, the Analysis Plan, the Init Snapshot, Manifest mappings, and relevant accepted Wiki knowledge. Read optional Task Records only when they contain partial or supplemental findings not yet represented in canonical outputs. Do not reconstruct a new Repository Map when the Init mapping remains valid.
2. Create or update the canonical Process overview with only supported baseline knowledge: responsibility, boundary, implementing repositories, evident entry point, known Profile applicability, material behavior actually investigated, and explicit unknowns.
3. Add deeper sections or separate Interface, Workflow, Module, Code Relation, Diagram, Profile, or ADR artifacts only when the analysis task and evidence justify their durable value. Do not create empty sections, placeholder pages, or exhaustive catalogues.
4. Inspect only Profiles present or explicitly in scope. Do not generalize a claim across Profiles without evidence for each applicable implementation.
5. Split material factual statements into atomic Claims and map them to exact Evidence records with repository, full commit, path, locator, evidence type, and supports/contradicts/qualifies relation.
6. Update Page-Source Map entries only for pages and sources actually inspected. Preserve human edits and existing candidate/accepted state boundaries.
7. For each in-scope Process, set Manifest `wiki_coverage.status` to `documented` only after its canonical Process page exists and has a matching Page-Source Map entry. Record the exact page ID/path. Use `intentionally_omitted` only with a valid human decision; use `deferred` only with a real follow-up task.
8. Synchronize the index with actual candidate pages and statuses, add useful contextual links, persist the Analysis Plan run summary, and append the observed ingest event before freezing the candidate.

Process delivery status remains in the Source Manifest. Integrate checks the relevant Process pages and dispositions directly; LINT-015 computes full selected-scope and manifest-wide coverage from the Manifest and candidate Wiki and records it in the Lint Report. No separate Process Coverage Report is generated.

### 6. Interruption and continuation

If a run is interrupted, update incomplete task statuses and next actions in the Analysis Plan and summarize them in the Analysis Plan run summary. Save partial Task Records only when needed to preserve findings not yet in canonical outputs. On a later invocation, revalidate Source Manifest revisions and the Wiki base/candidate revision, then continue only incomplete tasks. No Session, Checkpoint, Context Pack, Handoff Note, or separate resume protocol is used.
### 7. Candidate delivery and quality-gate handoff

Required outputs:

- Reused Init Report / Repository Discovery Snapshot reference, plus a concise record of any targeted refresh.
- In-scope Process disposition reconciliation against the Manifest and a compact Analysis Plan task registry.
- Completed task findings in canonical Process pages and Claim/Evidence records; optional Task Records only for partial/blocked/complex work.
- Canonical minimal Process overview pages for documented in-scope Processes.
- Atomic Claims and exact Evidence records for material factual statements.
- Page-Source Map entries for pages and sources actually inspected.
- Updated Manifest `wiki_coverage` dispositions and synchronized index.
- Completed Analysis Plan with run outcome, gaps/next actions, observed ingest event, and proposed Wiki diff.

Keep generated content in the candidate Change Set. Ingest does not run Lint, independent Review, Human Approval, or Publication itself; it returns the candidate and its evidence package to the workflow orchestrator. The orchestrator applies the user's execution boundary and runs the applicable gates. No Skill may self-approve or publish.

## Failure behavior

Follow docs/failure-handling.md and docs/context-management.md. A failure in one repository or task may allow independent scopes to continue, but report PARTIAL/BLOCKED as appropriate. A commit mismatch, missing required context, unresolved conflict, sensitive-data exposure, or invalid evidence locator blocks the affected scope. Do not summarize only a README or a subset of files and call the Process complete.

## Prohibited shortcuts

- Do not equate one Repository with one Process.
- Do not equate one task or one inspected file set with complete Process coverage.
- Do not equate task `status: complete` with Manifest `wiki_coverage.status: documented`.
- Do not mark a Process intentionally omitted without an explicit, resolvable human decision.
- Do not report Process Coverage PASS when an in-scope Process is pending/deferred or lacks its page/Page-Source Map binding.
- Do not bulk-read an entire repository into one context.
- Do not repeat full discovery when a matching Init Snapshot is available.
- Do not invent completion after truncation, interruption, or missing required records/evidence.
- Do not infer platform support from names, directories, macros, or build targets.
- Do not infer runtime relationships from CMake.
- Do not invent startup order, IPC semantics, permission behavior, or suspend/resume support.
- Do not copy secrets into Wiki pages or evidence excerpts.
- Do not overwrite human-authored content or self-approve the candidate.
