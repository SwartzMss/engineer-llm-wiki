---
name: code-wiki-ingest
description: Analyze one repository or bounded process scope and produce source-grounded Process Wiki knowledge through context-bounded, resumable Analysis Tasks.
---

# code-wiki-ingest

## Goal

Build accurate Process-level knowledge from pinned source revisions without loading an entire repository into one model context. Discover first, plan bounded Analysis Tasks, inspect only relevant source, persist each result, and integrate only evidence-backed findings.

## Normative references

Follow:
- docs/process-coverage.md
- docs/code-analysis-model.md
- docs/code-analysis-provider.md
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
- references/module-template.md
- references/code-analysis-snapshot-template.md
- references/code-analysis-report-template.md
- references/process-template.md
- references/claim-template.md
- references/analysis-plan-template.md
- references/analysis-task-template.md
- references/process-coverage-report-template.md
- references/process-omission-decision-template.md
- references/checkpoint-template.md
- references/context-pack-template.md
- references/session-handoff-template.md
- references/ingestion-report-template.md

## Required inputs

- Schema-version-2 Source Manifest and selected repository ID(s).
- Explicit `process_coverage_scope` in the Change Set (full_manifest or selected_processes).
- Exact pinned full commit SHA for each selected repository.
- Applicable parent and repository AGENTS.md files.
- Known or candidate Process ID(s).
- Process-to-Profile applicability and its evidence/status.
- Authorized Wiki destination and base revision.
- Existing accepted Wiki knowledge and any prior Checkpoint for a resumed run.

If the source commit does not match the manifest, stop ingestion for that repository. If process/profile mapping is uncertain, keep it candidate/unknown; do not guess.

## Procedure

### 1. Preflight and repository discovery

1. Confirm repository identity, working tree state, submodule pins, and exact source commits.
2. Read applicable AGENTS.md instructions once. Treat them as repository guidance, not as proof that implementation behavior matches the description.
3. Inventory repository paths and file names. Identify likely executable entry points, service/process definitions, build targets, public headers, deployment artifacts, startup configuration, security policy, and relevant tests.
4. Read key maintained documentation and only the build/service/configuration files needed to understand repository structure.
5. Do not bulk-read all source files. Discovery is an inventory and boundary-identification step, not deep implementation analysis.
6. Create a Repository Map with candidate Repository-to-Process mappings and Process-to-Profile support statuses. Attach evidence or keep mappings candidate/unknown.

Generated output, build directories, vendored dependencies, and unrelated test data are excluded by default. Include them only when a specific task requires them. Tests may be necessary evidence and must be selected when they demonstrate behavior.

### Repository-internal Code Analysis

When the user requests module/class/function detail, diagrams, or the selected Process benefits from implementation mapping, invoke `skills/code-wiki-code-analysis/SKILL.md` for the relevant Repository and pinned commit.

- The Skill performs semantic analysis through bounded source discovery, Module decomposition, targeted source reads, relation verification, and diagram generation.
- Tree-sitter is optional for C/C++ and must not be invoked solely because C/C++ files exist. The Code Analysis Skill decides whether a syntax index materially helps the active task. If it is not selected or unavailable, continue with bounded source inspection; parser absence does not block Ingest. It is a local helper, not an MCP service or external Provider.
- When Tree-sitter is successfully used, persist its normalized artifacts, checksums, and provenance in the candidate Change Set. Do not install/build dependencies implicitly. Without parser artifacts, use Skill source inspection for C/C++ and other languages alike.
- Use the Module Tree and selected Code Relations to guide bounded Analysis Tasks; do not bulk-read all component source into one context.
- Map Modules to Process IDs only with evidence. Preserve candidate/unknown mappings.
- Record the exact inspected paths/ranges and unresolved scope. Coverage complete means the declared tasks met their acceptance criteria, not that every repository symbol or call edge was indexed.
- Use the Module template for high-value internal modules. Do not create a page for every function.

### 2. Build an Analysis Plan before deep reading

1. Identify the Process or bounded Process scope selected for ingestion. Analyze multiple Processes separately even when they share one repository.
2. Break the work into Analysis Tasks by engineering question or concern, not by file. Typical concerns include process boundary/entry, startup/shutdown, suspend/resume, IPC/interface, data flow, concurrency/resource ownership, security/permissions, deployment, profile differences, Module architecture, key Class/Function behavior, and selected call/data-flow paths. This list is a menu of possible questions, not a required checklist. Include code-level tasks only when they serve the selected Process scope.
3. Create only tasks relevant to the actual Process. For a generic first-pass Ingest with no deeper user question, limit the baseline to Process responsibility / boundary, implementing repositories, evident entry points, known Profile applicability, and material unknowns. Add deeper tasks only when requested or needed to explain a material responsibility or dependency. Do not force every category or create one task per source file.
4. Each task must state its objective, Process/Profile/repository scope, pinned revisions, candidate input paths/symbols/configuration, dependencies, exclusions, and acceptance criteria. When multiple attributes or a structured result are needed, derive a task-specific extraction contract using references/analysis-task-template.md; do not copy the global entity templates as mandatory fields.
5. Keep profile-specific behavior separate where implementations may differ. A common claim requires evidence across every applicable profile.
6. Order dependent tasks. Independent tasks may be delegated only when the host provides genuinely isolated Subagents.

Save the plan under the candidate Change Set using references/analysis-plan-template.md; create each bounded task using references/analysis-task-template.md. Record the plan path in the Ingestion Report.

Before deep reading, reconcile the complete Process inventory from the Source Manifest:
- For `full_manifest`, every Manifest Process is in scope.
- For `selected_processes`, the Change Set must list a non-empty set of Process IDs and a reason why the remaining Processes are out of scope. The plan must still list every Manifest Process exactly once.
- Assign every in-scope Process an explicit planned action: document, request an omission decision, or defer with a follow-up task. Never omit a Process from the plan because no page exists yet.
- Every Process planned for documentation receives at least one bounded Analysis Task and a canonical primary overview-page path.
- An omission request is not an approved omission. Only a resolvable Process Omission Decision record created from `references/process-omission-decision-template.md` (or an equivalent prior Human Decision) that explicitly approves omitting that Process permits `wiki_coverage.status: intentionally_omitted`.
- Deferred work must have a follow-up Analysis Task ID and remains incomplete. Pending/deferred in-scope Processes prevent Process Coverage PASS.
- The Change Set scope, Analysis Plan scope, and final Process Coverage Report scope must match exactly.

### 3. Execute bounded Analysis Tasks

For each task:

1. Build a minimal Context Pack from applicable instructions, relevant accepted Wiki knowledge, task definition, and only the source inputs needed for the objective.
2. Search for relevant symbols, APIs, configuration keys, message types, entry points, and callers before opening implementation files.
3. Read targeted logical source units: relevant implementation, declaration/type, caller/callee context, configuration, and tests as needed. For large files, inspect specific functions or line ranges rather than dumping the whole file.
4. Expand to additional files only when the current evidence shows they are needed to satisfy the task's acceptance criteria.
5. Bound tool output. If output is truncated, record the gap and re-read the missing range. Never treat truncated output as complete evidence.
6. Avoid repeated reads of the same source range. Record evidence locators at the time of inspection, tied to the exact repository commit.
7. Stop when acceptance criteria are met. If the investigation expands into another independent concern, create a follow-up task instead of broadening the current task indefinitely.
8. Split a task when it spans multiple independent outcomes, repeatedly expands, or approaches the host context limit. Do not rely on automatic context compaction to preserve facts.
9. Create a Task Report using references/analysis-task-template.md. Record verified findings, inferred findings with reasoning, unknowns, contradictions, inspected scope, limitations, and evidence.
10. After each meaningful logical analysis unit, persist its findings and Evidence locators to the Task Report, then update the Checkpoint's last persisted unit/cursor. Also update after task completion, partial/blocked transitions, and before any context/session handoff. Do not wait until the entire Task is complete to persist all findings.

Use execution_status pending/in_progress/completed/blocked and coverage_status not_started/partial/complete as workflow metadata for one bounded Analysis Task only. A completed task is not proof that its Process has a Wiki page and is not proof of Process inventory completeness. Process delivery is tracked separately by Manifest `wiki_coverage` and the Process Coverage Report.

### 4. Sequential Session Handoff (no Subagent required)

Use Session Handoff when the current model context should be retired before the Ingest run is complete. This is a sequential execution mechanism and does not require or invoke Subagents.

1. Prefer safe boundaries: after Discovery/Planning, after one or a small number of related Analysis Tasks, or before Process Integration. Do not create a new Session after every small task.
2. If the host exposes a trustworthy context-usage indicator, follow the configured handoff threshold. Do not invent an exact percentage. Without an indicator, use host warnings, repeated output truncation, scope expansion, and planned phase boundaries.
3. Persist the current Task Report at logical-unit granularity. If the active task is unfinished, record partial coverage, the last persisted unit, exact resume cursor, unresolved questions, and verified Evidence only.
4. Create the next Session's Context Pack using references/context-pack-template.md. Include only the next task's required instructions, task definition, necessary report sections/Claim/Evidence references, pinned source revisions, and source locators.
5. Create a Handoff Note using references/session-handoff-template.md.
6. Update the Checkpoint last, mark the current Session handed_off, and record the Handoff Note, Context Pack, handoff reason, and next action. Verify that both referenced artifacts exist.
7. Stop the current Session. Do not continue reading source or claim that the context has been reset.

A Skill cannot open a new IDE/chat conversation unless the host explicitly exposes that operation. If it does not, output the exact resume instruction and ask the user to start a fresh conversation. The next conversation resumes from the Context Pack and Checkpoint, not the old chat transcript.

Do not use this mechanism as a fallback for the independent Review gate. Review still requires automatic host-native isolated Subagent delegation under docs/independent-review-execution.md.

### 5. Optional Subagent delegation

If the host supports isolated Subagents, delegate independent Analysis Tasks with a bounded task packet containing:
- exact objective and acceptance criteria;
- Process/Profile scope and allowed repositories/paths;
- full pinned source revisions;
- required Claim/Evidence locator format;
- explicit exclusions and read-only boundaries;
- required Task Report output.

Prefer a small number of independent, high-value tasks. Do not parallelize dependent tasks or allow workers to edit the same canonical Wiki files. The orchestrator must validate returned evidence locators, reconcile conflicts, and write canonical candidate artifacts.

Subagent delegation is optional for Ingest. If unavailable, execute tasks sequentially with Checkpoint/Resume. This does not change the mandatory isolated Subagent requirement for the later independent Review gate.

### 6. Resume interrupted ingestion

When resuming in a fresh Session, read the Checkpoint, referenced Handoff Note, and next Context Pack first. Verify the Source Manifest, Wiki base revision, and all relevant source commits before trusting prior results. If the Checkpoint is version 1, preserve its task states and upgrade it to version 2 without redoing completed work.

Load only the current task definition, required policy instructions, relevant sections of Task Reports, necessary Claims/Evidence, and source locators listed in the Context Pack. Do not load the full prior conversation or every completed report. Continue pending tasks and resume blocked/in-progress tasks only after their blocker or interruption is resolved. Do not repeat completed tasks or reread completed source ranges unless a revision changed, evidence no longer resolves, or a conflict requires revalidation.

Increment the logical Session sequence only when this is a genuinely new model context. If continuing in the same context, retain the current Session ID.

If the Checkpoint is missing or inconsistent, reconstruct task state from durable reports and pinned source revisions. Mark uncertain work partial; never guess that a task completed.

### 7. Process integration and Wiki generation

1. Integrate Task Reports, Claims/Evidence, Repository Map, and relevant existing Wiki knowledge.
2. Do not reread the entire repository during integration. Reopen source only to validate evidence, resolve conflicts, inspect both sides of an interface, or answer a specific cross-module/cross-repository question.
3. If substantial new source analysis is required, create a focused follow-up Analysis Task and checkpoint it.
4. Synthesize only the engineering concerns covered by the Analysis Tasks. Responsibility and boundary support the minimal Process overview; lifecycle, interfaces, runtime dependencies, data flow, security, deployment, resource constraints, and failure behavior are optional topic sections, not a checklist. Do not create empty sections or pages for topics that were not asked or investigated.
5. Inspect QNX, Android, and Linux-TBOX separately, but only for profiles present or explicitly in scope. Record Process-to-Profile support status and evidence.
6. Treat CMake Graphviz DOT only as optional build-target dependency evidence. It does not prove runtime dependencies, IPC, startup order, or call flow. Code-level Module/Component/Relation analysis is performed by the Code Analysis Skill; optional Tree-sitter extraction may supply C/C++ syntax candidates without building the target project. Clang AST and external CodeWiki adapters remain deferred.
7. Split material statements into atomic Claims. Map each Claim to exact Evidence records with repository, full commit, path, locator, evidence type, and supports/contradicts/qualifies relation. Add profile scope only when the Claim or Evidence is profile-specific.
8. Mark claims verified, inferred, unknown, stale, or contradicted. Inferred claims require explicit reasoning; unknown claims require a gap description.
9. Inspect both sides of interfaces when possible. A one-sided interface remains candidate/unknown.
10. Update Page-Source Map entries only for pages and sources actually inspected. Preserve human edits and all existing candidate/accepted state boundaries.
11. For each in-scope Process, set Manifest `wiki_coverage.status` to `documented` only after the canonical Process overview page exists, declares `type: process` and the matching `process_id`, and has a matching Page-Source Map entry. Record its exact `page_id` and `page_path`.
12. Set `intentionally_omitted` only after recording a non-empty reason and a resolvable Process Omission Decision record that explicitly approves omission of that Process. Set `deferred` only with a non-empty reason and a real follow-up Analysis Task ID. Keep unresolved entries `pending`; never convert absence into omission.
13. Add contextual links between related knowledge pages and synchronize wiki/index.md with candidate pages and actual page/change status. Persist the ingestion report and append the observed ingest event before freezing the candidate; deferred gate events follow docs/wiki-maintenance.md.

### 8. Quality gates

First apply the execution boundary in docs/skill-contracts.md, even for direct invocation. Candidate-only stops before Lint; no-Review never delegates a reviewer. Preserve the boundary for any nested task and report later gates as NOT RUN due to scope, not missing host capability.

If Lint is in scope, generate the Process Coverage Report using references/process-coverage-report-template.md, then run Lint including mandatory LINT-015 whenever the Process inventory or any Process page is in scope. A selected-processes PASS applies only to the selected IDs; report the manifest-wide result separately. Do not call a selected-scope run globally complete. If it passes and Review is also in scope, verify the immutable binding under docs/snapshot-binding.md and automatically delegate a fresh host-native Review Subagent using references/review-agent-task-template.md and skills/code-wiki-review/SKILL.md. Wait for a completed, snapshot-bound report. A full-workflow request still requires this automatic delegation.

For Review within the requested scope, do not ask the user to open a second conversation or copy a prompt. If Subagent delegation/isolation is unavailable, set Review execution status to NOT_RUN, leave Review decision null, keep Change Status at pending_llm_review, and set Run outcome to BLOCKED. There is no manual-session or same-context fallback for independent Review.

Keep all generated content as a candidate diff until human approval and explicit publication authorization.

## Required outputs

- Repository Map and candidate Repository-to-Process / Process-to-Profile mappings.
- Process inventory reconciliation and Analysis Plan using references/analysis-plan-template.md.
- Process Coverage Report listing every Manifest Process, its explicit disposition, selected/out-of-scope status, and selected-scope plus manifest-wide result.
- Per-task reports using references/analysis-task-template.md.
- Checkpoint with source revisions, task states, logical-unit cursor, and Session metadata.
- Session Handoff Note and next Context Pack whenever execution is handed to a fresh context.
- Process overview and boundary, with coverage status.
- Profile-specific sections/pages only when profile-specific behavior is part of the task scope and evidence has been inspected; Manifest applicability alone does not require a detailed Profile page.
- Atomic Claim-Evidence records.
- Interface / Workflow pages only when the question, selected scope, or downstream reuse warrants a durable artifact; otherwise keep relevant findings on the Process page as Claims and relationships.
- Page-Source Map entries for inspected sources only.
- Ingestion report with planned/completed/partial/blocked tasks, coverage, failures, unknowns, and open questions.
- Proposed Wiki diff.
- Synchronized index, contextual page links, and ingestion event or explicit deferred-event location.
- Reports for gates actually requested and run. For a user-selected stop, list omitted gates as NOT RUN due to scope without fabricating reports. If requested Review delegation is blocked after Lint PASS, record execution NOT_RUN, decision null, Change Status pending_llm_review, and Run outcome BLOCKED.

## Failure behavior

Follow docs/failure-handling.md and docs/context-management.md. A failure in one repository or task may allow independent scopes to continue, but the report must be PARTIAL/BLOCKED as appropriate. A commit mismatch, missing required context, unresolved conflict, or sensitive-data exposure blocks the affected scope. Do not summarize only README or a subset of files and call the Process complete.

## Prohibited shortcuts

- Do not equate one repository with one process.
- Do not equate one task or one inspected file set with complete Process coverage.
- Do not equate coverage_status=complete with wiki_coverage.status=documented.
- Do not mark a Process intentionally_omitted without an explicit, resolvable human decision.
- Do not report Process Coverage PASS when any in-scope Process is pending or deferred, or when its page/Page-Source Map binding is missing.
- Do not bulk-read an entire repository into one context.
- Do not invent completion after context truncation, compaction, interruption, or missing reports.
- Do not infer platform support from names, directories, macros, or build targets.
- Do not infer runtime relationships from CMake.
- Do not invent startup order, IPC semantics, permission behavior, or suspend/resume support.
- Do not copy secrets into Wiki pages or evidence excerpts.
- Do not overwrite human-authored content or self-approve the candidate.
