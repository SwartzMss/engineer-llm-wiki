---
name: code-wiki-ingest
description: Understand a pinned source repository and produce a concise, evidence-backed Code Wiki through question-driven, bounded source analysis.
---

# code-wiki-ingest

## Goal

Produce a useful first explanation of the selected repository or code scope without exhaustive file reading, mandatory entity discovery, or premature deep analysis.

Start by understanding what the repository is for, how it is organized, and how its main execution or data paths work. Derive deeper questions from actual source evidence and user intent. Do not require a user question when the user asks for a general repository Wiki, but do not force every possible topic into the first pass.

## Normative references

Follow docs/context-management.md, docs/skill-contracts.md, docs/independent-review-execution.md, docs/wiki-schema.md, docs/question-driven-extraction.md, docs/claim-evidence-model.md, docs/source-evidence.md, docs/state-machine.md, docs/failure-handling.md, docs/language-policy.md, and docs/wiki-maintenance.md.

Use references/repository-template.md, references/claim-template.md, references/analysis-plan-template.md, and references/analysis-task-template.md. Create optional entity pages only when justified.

## Required inputs

- Source Manifest with repository IDs and pinned full commit SHAs.
- Selected repository ID(s) or bounded source scope.
- Applicable AGENTS.md instructions.
- Authorized Wiki destination and base revision.
- Existing accepted Wiki knowledge.
- Matching Init Report / Repository Discovery Snapshot when available.
- Prior Analysis Plan and referenced optional Task Records only when continuing interrupted work.

If a selected source commit does not match the Manifest, stop analysis for that repository. If the working tree contains tracked modifications, do not cite them as evidence for the pinned commit; either use a clean pinned checkout or explicitly establish a separate authorized source snapshot.

## Procedure

### 1. Validate and reuse repository discovery

1. Confirm repository identity, working-tree state, submodule pins, and exact source commits against the Manifest.
2. Reuse the Init Snapshot only when repository identity, path, full commit, and working-tree state match.
3. Treat candidate paths as navigation hints, not implementation evidence.
4. Read applicable AGENTS.md instructions. Treat repository instructions as guidance, not proof of behavior.
5. Do not repeat full path inventory when the Snapshot is valid.
6. If the Snapshot is absent or stale, refresh only the affected repository/scope and record why.
7. Exclude generated output, build directories, vendored dependencies, and unrelated test data by default unless the task requires them.

### 2. Build a small Analysis Plan

Create one baseline task for the selected repository or user-requested scope. Split only when concerns are materially independent or a task becomes too large.

The first pass should usually establish:
- repository purpose and intended users/runtime context when evidenced;
- major subsystems or directories and their responsibilities;
- main entry points and the primary execution/data paths;
- important dependencies, interfaces, configuration, and external integrations;
- build/test structure and practical constraints;
- explicit unknowns, conflicts, and uninspected areas.

These are guiding questions, not required headings. Omit irrelevant items. Do not create one task per directory, file, function, or possible engineering dimension.

The Analysis Plan records task objective, repository IDs and pinned commits, relevant source areas, exclusions, acceptance criteria, status, output references, and next action. Derive task-specific extraction fields only when multiple attributes or relationship tracing need a structured contract.

### 3. Execute bounded source analysis

For each task:

1. Build a minimal working context from applicable instructions, valid Init Snapshot entries, accepted Wiki knowledge, task objective, and only required source inputs.
2. Search for relevant symbols, APIs, configuration keys, entry points, callers, and tests before opening implementation files.
3. Read the smallest useful logical source units: implementation, declarations/types, necessary caller/callee context, configuration, docs, and tests as needed.
4. Expand only when current evidence shows additional files are needed to satisfy acceptance criteria.
5. Bound tool output. If truncated, inspect the missing range; never treat truncated output as complete evidence.
6. Record exact source locators tied to the exact repository commit.
7. Stop when the repository-level explanation or task acceptance criteria are met. Create a focused follow-up task for a genuinely separate concern.
8. Persist completed findings directly in canonical Wiki pages and Claim/Evidence records. Use optional Task Records only for partial/blocked/interrupted work or supplemental detail not represented in canonical outputs.

Use atomic Claims for material factual statements, not every sentence or navigation hint. Inferred Claims require explicit reasoning; unknowns require a concrete gap. Do not promote every observed symbol or relation into a global schema entity.

### 4. Deeper source investigation when useful

Deeper code investigation is part of Ingest, not a separate workflow. When the repository overview or task requires more detail, continue with bounded source inspection:

- Inspect relevant declarations and implementations, then follow only the callers, callees, data paths, configuration, and tests needed to explain the behavior.
- Analyze module boundaries, symbol relationships, state transitions, resource ownership, concurrency, and error handling only when they materially improve the Wiki or satisfy task acceptance criteria.
- Keep symbol and relationship inventories selective; do not create a page for every function or claim to have a complete call graph.
- Verify every material finding against the pinned source and preserve unresolved targets or ambiguous relationships as unknown.
- Do not require a parser, AST, compiler-backed analyzer, external provider, or separate Code Analysis Skill.

### 5. Write the repository Wiki

1. Create or update a repository overview page with only supported knowledge: purpose, boundaries, major areas, entry points, main paths, important dependencies/interfaces, build/test conventions, constraints, and unknowns as relevant.
2. Add Module, Component, Interface, Workflow, Process, System, Profile, Code Relation, or Diagram pages only when the task and evidence justify durable value.
3. Split material factual statements into atomic Claims and map them to exact Evidence records with repository, full commit, path, locator, evidence type, and supports/contradicts/qualifies relation.
4. Update Page-Source Map entries only for pages and sources actually inspected. Preserve human edits and existing content state.
5. Synchronize index and contextual links. Complete the Analysis Plan run summary and observed operation event before freezing the candidate.
6. Return the candidate Wiki diff and evidence package to the orchestrator. Ingest does not self-run or bypass required gates.

## Interruption and continuation

If interrupted, update incomplete task status and next action in the Analysis Plan. Save a partial Task Record only when verified findings or continuation details cannot be preserved in canonical outputs and the Plan. Resume only after revalidating source revisions and Wiki base/candidate revision.

## Required outputs

- Reused Init Snapshot reference or concise targeted discovery refresh.
- Analysis Plan with bounded tasks and status.
- Repository overview and only-when-needed supporting pages.
- Atomic Claims and exact Evidence for material facts.
- Page-Source Map entries for pages and sources actually inspected.
- Updated index and contextual links.
- Completed Analysis Plan run summary, gaps/next actions, and proposed Wiki diff.

## Failure behavior

Report inaccessible paths, source mismatches, truncated reads, unresolved conflicts, and partial scope honestly. Do not summarize only a README or a small subset of files and call the entire repository understood.

## Prohibited shortcuts

- Do not bulk-read an entire repository into one context.
- Do not repeat full discovery when a matching Init Snapshot is available.
- Do not infer behavior from names, directory structure, build dependencies, or comments alone.
- Do not create mandatory Process inventories, per-Process tasks, or per-Process pages.
- Do not invent architecture, call flow, runtime dependencies, startup order, or platform support.
- Do not copy secrets into Wiki pages or evidence excerpts.
- Do not overwrite human-authored content or self-approve the candidate.
