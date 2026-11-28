---
name: code-wiki-ingest
description: Understand one or more pinned source repositories and produce a concise, evidence-backed Code Wiki through question-driven, bounded source analysis.
---

# code-wiki-ingest

## Goal

Produce a useful explanation of the selected repository or repositories without exhaustive file reading, mandatory entity discovery, or premature deep analysis. When the task spans repositories, perform the required synthesis inside the same Ingest run.

Start by understanding what each selected repository is for, how it is organized, and how its main execution or data paths work. Derive deeper questions from actual source evidence and user intent. Do not require a user question when the user asks for a general repository Wiki, but do not force every possible topic into the first pass.

## Normative references

Follow docs/context-management.md, docs/skill-contracts.md, docs/ai-review-execution.md, docs/wiki-schema.md, docs/question-driven-extraction.md, docs/claim-evidence-model.md, docs/source-evidence.md, docs/state-machine.md, docs/failure-handling.md, docs/language-policy.md, and docs/wiki-maintenance.md.

Use references/claim-template.md, references/evidence-template.md, and references/analysis-plan-template.md for every normal Ingest. `references/analysis-task-template.md` is optional: do not create a Task Record by default. Create one only when a complex task-specific extraction contract or partial/blocked/interrupted findings cannot be represented adequately in the Analysis Plan and canonical Wiki outputs. Create optional entity pages only when justified.

## Required inputs

- Source Manifest with Source IDs and immutable Revision IDs. A legacy schema-v3 Manifest may be read in compatibility mode.
- Selected Source ID(s) or bounded source scope. The currently implemented Code Profile accepts Git Adapter sources only.
- Applicable AGENTS.md instructions.
- Authorized Wiki destination and base revision.
- Existing accepted Wiki knowledge.
- Matching Init Report / Source Discovery Snapshot when available.
- Prior Analysis Plan and referenced optional Task Records only when continuing interrupted work.

Determine the workspace storage mode from the Source Manifest before writing. Manifest, Evidence, and Page-Source Map must all use the same generation: v4 / v2 / v2 or legacy v3 / legacy Evidence / v1. If they disagree, stop and route to explicit migration; do not guess or repair the records during Ingest. In v3 mode, treat legacy repository_id / commit as the Source ID / Revision ID aliases in task planning while retaining the legacy Evidence and Page-Source Map shapes; in v4 mode, write only v2 records.

If a selected source revision does not match the Manifest, stop analysis for that Source. If the working tree contains tracked modifications, do not cite them as evidence for the pinned commit; either use a clean pinned checkout or explicitly establish a separate authorized source snapshot.

## Procedure

### 1. Validate and reuse source discovery

1. Confirm Source identity, Adapter, working-tree state, submodule pins where applicable, and exact Revision IDs against the Manifest.
2. Reuse the Init Snapshot only when Source identity, Adapter, immutable Revision ID, locator semantics, and relevant access / checkout state match.
3. Treat candidate paths as navigation hints, not implementation evidence.
4. Read applicable AGENTS.md instructions. Treat repository instructions as guidance, not proof of behavior.
5. Do not repeat full path inventory when the Snapshot is valid.
6. If the Snapshot is absent or stale, refresh only the affected Source / scope and record why.
7. Exclude generated output, build directories, vendored dependencies, and unrelated test data by default unless the task requires them.

### 2. Build a small Analysis Plan

Create one baseline task for each selected repository. If the user's objective spans repositories, add a bounded synthesis task to the same Analysis Plan, scoped only to the relevant repositories and relationships. Split further only when concerns are materially independent or a task becomes too large.

The first pass should usually establish:
- repository purpose and intended users/runtime context when evidenced;
- major subsystems or directories and their responsibilities;
- main entry points and the primary execution/data paths;
- important dependencies, interfaces, configuration, and external integrations;
- build/test structure and practical constraints;
- explicit unknowns, conflicts, and uninspected areas.

These are guiding questions, not required headings. Omit irrelevant items. Do not create one task per directory, file, function, or possible engineering dimension.

The Analysis Plan records each task's objective, Source IDs and immutable Revision IDs, relevant source areas, exclusions, acceptance criteria, status, output references, and next action. A cross-source synthesis task must name every participating Source and exact Revision ID. Derive task-specific extraction fields only when multiple attributes or relationship tracing need a structured contract.

### 3. Execute bounded source analysis

For each task:

1. Build a minimal working context from applicable instructions, valid Init Snapshot entries, accepted Wiki knowledge, task objective, and only required source inputs.
2. Search for relevant symbols, APIs, configuration keys, entry points, callers, and tests before opening implementation files.
3. Read the smallest useful logical source units: implementation, declarations/types, necessary caller/callee context, configuration, docs, and tests as needed. Follow relevant state transitions, resource ownership, concurrency, and error paths only when they materially explain the behavior or satisfy acceptance criteria.
4. Expand only when current evidence shows additional files are needed to satisfy acceptance criteria.
5. Bound tool output. If truncated, inspect the missing range; never treat truncated output as complete evidence.
6. Record exact Adapter-defined source locators tied to the exact Source Revision.
7. For a multi-repository task, verify each material cross-repository relationship against evidence from both sides where available. Keep build dependencies, runtime behavior, interfaces, and ownership distinct; mark inaccessible counterparts or unresolved direction explicitly.
8. Stop when the repository-level explanation or task acceptance criteria are met. Create a focused follow-up task for a genuinely separate concern.
9. Persist completed findings directly in canonical Wiki pages and Claim/Evidence records. Create an optional Task Record only when its task-specific extraction contract or partial/blocked/interrupted findings cannot be represented adequately in the Analysis Plan and canonical outputs.

Use atomic Claims for material factual statements, not every sentence or navigation hint. Inferred Claims require explicit reasoning; unknowns require a concrete gap. Do not promote every observed symbol or relation into a global schema entity.

### 4. Write the repository Wiki

1. Create or update one `overview.md` page for each selected repository as its default human-readable entry point. Cover only supported knowledge: purpose, boundaries, major areas, entry points, main paths, important dependencies/interfaces, build/test conventions, constraints, and unknowns as relevant. Keep structured Git Source identity and provenance (canonical reference, workspace path, full commit Revision IDs, checkout state, and relevant submodule pins) in the Source Manifest; do not duplicate that inventory in the overview. Do not create a separate Repository Inventory Page by default; add one only when an explicit user requirement or a concrete navigation need cannot be served by the Manifest and overview.
2. When a multi-repository task needs a durable shared explanation, add one higher-level page describing only the evidenced relationships and boundaries. Do not create it merely because multiple repositories were selected.
3. Add Module, Component, Interface, Workflow, Code Relation, Configuration Variant, or Diagram pages only when the task and evidence justify durable value.
4. Split material factual statements into atomic Claims and map them to Evidence v2 records with Source ID, Revision ID, Adapter-defined locator, evidence type, and supports / contradicts / qualifies relation. In a legacy v3 workspace, retain the legacy Evidence shape.
5. Update Page-Source Map entries only for pages and sources actually inspected. Preserve human edits and existing content state.
6. Synchronize index and contextual links. Complete the Analysis Plan run summary and observed operation event before freezing the candidate.
7. Return the candidate Wiki diff and evidence package to the orchestrator. Ingest does not self-run or bypass required gates.

## Interruption and continuation

If interrupted, update incomplete task status and next action in the Analysis Plan. Save a partial Task Record only when verified findings or continuation details cannot be preserved in canonical outputs and the Plan. Resume only after revalidating source revisions and Wiki base/candidate revision.

## Required outputs

- Reused Init Snapshot reference or concise targeted discovery refresh.
- Analysis Plan with bounded tasks and status.
- Repository overview pages and only-when-needed cross-repository synthesis / supporting pages.
- Atomic Claims and exact Evidence records for material facts (Evidence v2 in a v4 workspace; legacy shape in a v3 workspace).
- Page-Source Map entries for pages and sources actually inspected.
- Updated index and contextual links.
- Completed Analysis Plan run summary, gaps/next actions, and proposed Wiki diff.

## Failure behavior

Report inaccessible paths, source mismatches, truncated reads, unresolved conflicts, and partial scope honestly. Do not summarize only a README or a small subset of files and call the entire repository understood.

## Prohibited shortcuts

- Do not bulk-read an entire repository into one context.
- Do not repeat full discovery when a matching Init Snapshot is available.
- Do not infer behavior from names, directory structure, build dependencies, or comments alone.
- Do not create mandatory domain inventories or one-task-per-entity/page breakdowns.
- Do not invent architecture, call flow, runtime dependencies, startup order, or configuration/environment support.
- Do not copy secrets into Wiki pages or evidence excerpts.
- Do not overwrite human-authored content or self-approve the candidate.
