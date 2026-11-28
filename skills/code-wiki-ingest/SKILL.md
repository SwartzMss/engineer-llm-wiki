---
name: code-wiki-ingest
description: Understand one or more pinned source repositories and produce a concise, evidence-backed Code Wiki through question-driven, bounded source analysis.
---

# code-wiki-ingest

## Goal

Produce a useful explanation of the selected repository or repositories without exhaustive file reading, mandatory entity discovery, or premature deep analysis. When the task spans repositories, perform the required synthesis inside the same Ingest run.

Start by understanding what each selected repository is for, how it is organized, and how its main execution or data paths work. Derive deeper questions from actual source evidence and user intent. Do not require a user question when the user asks for a general repository Wiki, but do not force every possible topic into the first pass.

## Normative references

Follow docs/context-management.md, docs/skill-contracts.md, docs/knowledge-profiles.md, docs/ai-review-execution.md, docs/wiki-schema.md, docs/question-driven-extraction.md, docs/claim-evidence-model.md, docs/source-evidence.md, docs/state-machine.md, docs/failure-handling.md, docs/language-policy.md, and docs/wiki-maintenance.md. Load and apply `profiles/code.md` as this Skill's active Profile.

Use references/claim-template.md, references/evidence-template.md, and references/analysis-plan-template.md for every normal Ingest. `references/analysis-task-template.md` is optional: do not create a Task Record by default. Create one only when a complex task-specific extraction contract or partial/blocked/interrupted findings cannot be represented adequately in the Analysis Plan and canonical Wiki outputs. Create optional entity pages only when justified.

## Required inputs

- Source Manifest schema v4 with Source IDs and immutable Revision IDs.
- Selected Source ID(s) or bounded source scope. This Skill's current execution path supports Git Adapter sources only; its active reasoning Profile is `code`.
- Active Profile: `code` (`profiles/code.md`). This Code-specific Skill does not execute the Spec / Design or Architecture Synthesis Profiles.
- Applicable AGENTS.md instructions.
- Authorized Wiki destination and base revision.
- Existing accepted Wiki knowledge.
- Matching Init Report / Source Discovery Snapshot when available.
- Prior Analysis Plan and referenced optional Task Records only when continuing interrupted work.

Before writing, require a valid Manifest v4 and Page-Source Map v2, and validate every existing Evidence record as schema v2. An empty Evidence collection is valid; new records must use Evidence v2. If a required Manifest / Map artifact is absent or any existing record is malformed, unsupported, or mismatched, stop and report INVALID; do not infer aliases, repair records, or migrate another generation.

If a selected source revision does not match the Manifest, stop analysis for that Source. If the working tree contains tracked modifications, do not cite them as evidence for the pinned commit; either use a clean pinned checkout or explicitly establish a separate authorized source snapshot.

## Procedure

### 0. Activate the Code Profile

1. Load `profiles/code.md` and `docs/knowledge-profiles.md` before deriving analysis questions.
2. Record `code` as the active Profile in the Analysis Plan.
3. Keep this Skill's scope to code / implementation understanding. Repository documents may be supporting evidence, but a document-only or normative design question must not be silently treated as a Spec / Design task.

### 1. Validate and reuse source discovery

1. Confirm Source identity, Adapter, working-tree state, submodule pins where applicable, and exact Revision IDs against the Manifest.
2. Reuse the Init Snapshot only when Source identity, Adapter, immutable Revision ID, locator semantics, and relevant access / checkout state match.
3. Treat candidate paths as navigation hints, not implementation evidence.
4. Read applicable AGENTS.md instructions. Treat repository instructions as guidance, not proof of behavior.
5. Do not repeat full path inventory when the Snapshot is valid.
6. If the Snapshot is absent or stale, refresh only the affected Source / scope and record why.
7. Exclude generated output, build directories, vendored dependencies, and unrelated test data by default unless the task requires them.

### 2. Build a small Analysis Plan

Create only the tasks required by the declared Source and Code Profile scope. Follow `profiles/code.md` for first-pass task granularity and the initial repository-understanding questions. If the objective genuinely spans repositories, add one bounded synthesis task to the same Analysis Plan. Split further only when concerns are materially independent or a task becomes too large.

The Analysis Plan records the active Profile ID(s) and each task's Profile ID(s), objective, Source IDs and immutable Revision IDs, relevant source areas, exclusions, acceptance criteria, status, output references, and next action. A cross-source synthesis task must name every participating Source and exact Revision ID. Derive task-specific extraction fields only when multiple attributes or relationship tracing need a structured contract.

### 3. Execute bounded source analysis

For each task:

1. Build a minimal working context from applicable instructions, valid Init Snapshot entries, accepted Wiki knowledge, task objective, and only required source inputs.
2. Use the source-unit discovery and read-depth guidance in `profiles/code.md`; do not broaden the inspection beyond the task's acceptance criteria.
3. Expand only when current evidence shows additional source units are needed to satisfy acceptance criteria.
4. Bound tool output. If truncated, inspect the missing range; never treat truncated output as complete evidence.
5. Record exact Adapter-defined source locators tied to the exact Source Revision.
6. Verify material cross-repository relationships against evidence from both sides where available, following the relationship distinctions in `profiles/code.md`.
7. Stop when the repository-level explanation or task acceptance criteria are met. Create a focused follow-up task for a genuinely separate concern.
8. Persist completed findings directly in canonical Wiki pages and Claim/Evidence records. Create an optional Task Record only when its task-specific extraction contract or partial/blocked/interrupted findings cannot be represented adequately in the Analysis Plan and canonical outputs.

Use atomic Claims for material factual statements, not every sentence or navigation hint. Inferred Claims require explicit reasoning; unknowns require a concrete gap. Do not promote every observed symbol or relation into a global schema entity.

### 4. Write the repository Wiki

1. Follow `profiles/code.md` and `docs/wiki-schema.md` for repository overview and optional page organization. Keep structured Git Source identity and provenance in the Source Manifest; do not duplicate that inventory in knowledge pages.
2. When a multi-repository task needs a durable shared explanation, add one higher-level page describing only the evidenced relationships and boundaries. Do not create it merely because multiple repositories were selected.
3. Add optional Module, Component, Interface, Workflow, Code Relation, Configuration Variant, or Diagram pages only when the Code Profile guidance and source evidence justify durable value.
4. Split material factual statements into atomic Claims and map them to Evidence v2 records with Source ID, Revision ID, Adapter-defined locator, evidence type, and supports / contradicts / qualifies relation.
5. Update Page-Source Map entries only for pages and sources actually inspected. Preserve human edits and existing content state.
6. Synchronize index and contextual links. Complete the Analysis Plan run summary and observed operation event before freezing the candidate.
7. Return the candidate Wiki diff and evidence package to the orchestrator. Ingest does not self-run or bypass required gates.

## Interruption and continuation

If interrupted, update incomplete task status and next action in the Analysis Plan. Save a partial Task Record only when verified findings or continuation details cannot be preserved in canonical outputs and the Plan. Resume only after revalidating source revisions and Wiki base/candidate revision.

## Required outputs

- Reused Init Snapshot reference or concise targeted discovery refresh.
- Analysis Plan with bounded tasks and status.
- Repository overview pages and only-when-needed cross-repository synthesis / supporting pages.
- Atomic Claims and exact Evidence v2 records for material facts.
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
