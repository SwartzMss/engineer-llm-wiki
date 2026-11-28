---
name: wiki-ingest
description: Build or extend a source-grounded Engineering Wiki by applying the smallest useful Knowledge Profile set to one or more pinned Sources through their available Source Adapters.
---

# wiki-ingest

## Goal

Produce durable, evidence-backed engineering knowledge for the user's declared objective, using the selected Sources and Knowledge Profiles that the current execution environment can actually support.

Ingest is Source-driven and Profile-driven, not Repository-first:

- A **Source** is the logical origin being inspected; it may be a repository, document set, individual asset, or another Adapter-supported source.
- A **Profile** defines the knowledge perspective to apply; it is selected from the user's knowledge objective, not from the Source type or file extension.
- An **Ingest task** is a bounded knowledge objective. One task may use multiple Sources and Profiles. Do not create one task per Source, Profile, file, or entity by default.

The current executable Source Adapter is Git. This Skill can apply the `code`, `spec-design`, and `architecture-synthesis` Profiles when the selected Git-backed source units can actually be read and located by the current host. It does not implement external non-Git Sources or promise that every binary / structured format is readable. Report unsupported access or extraction as PARTIAL / BLOCKED; never infer successful coverage.

## Normative references

Follow:

- `docs/architecture.md`
- `docs/source-model.md`
- `docs/knowledge-profiles.md`
- `docs/context-management.md`
- `docs/skill-contracts.md`
- `docs/question-driven-extraction.md`
- `docs/claim-evidence-model.md`
- `docs/wiki-schema.md`
- `docs/ai-review-execution.md`
- `docs/state-machine.md`
- `docs/failure-handling.md`
- `docs/language-policy.md`
- `docs/wiki-maintenance.md`

Load only the Profile guidance selected for this task from `profiles/`. Do not load unrelated Profiles.

Use `references/claim-template.md`, `references/evidence-template.md`, and `references/analysis-plan-template.md` for normal Ingest. `references/analysis-task-template.md` is optional; do not create a Task Record by default.

## Required inputs

- A valid Source Manifest v4 with the selected Source IDs and immutable Revision IDs.
- The user's knowledge objective, or an explicit request for a general first-pass understanding.
- The smallest relevant Source scope and the authorized Wiki destination / base revision.
- Access to `docs/knowledge-profiles.md` and `profiles/` so the Skill can select and load the appropriate guidance; honor explicitly supplied Profile IDs when consistent with the objective.
- Access to each selected Source through its responsible Adapter, including exact locator creation / reopening for source-backed Evidence.
- Existing accepted Wiki knowledge and matching Init Discovery Snapshots when available.
- Applicable source instructions, read through the responsible Adapter.
- A prior Analysis Plan and relevant optional Task Records only when continuing interrupted work.

Before writing, require a valid Manifest v4 and Page-Source Map v2, and validate every existing Evidence record as schema v2. An empty Evidence collection is valid. Missing required artifacts or malformed, unsupported, or mismatched records are INVALID; stop and report the offending artifact. Do not infer aliases, repair records, or migrate another schema generation.

If source identity, immutable revision, required Adapter operations, or the authorized Wiki base cannot be established, do not begin evidence-backed extraction. Route to the applicable Init workflow only when it supports that Source; otherwise report the exact missing capability.

## Procedure

### 0. Resolve the knowledge objective and select Profiles

1. Interpret what the user wants to understand, compare, explain, or preserve. If the user asks for a general first-pass Wiki, derive the initial questions from the selected Profile guidance.
2. Identify the knowledge perspective needed for the answer. Select the smallest Profile set using `docs/knowledge-profiles.md`.
3. Select Profiles by the knowledge objective, never merely because a Source is a Git repository, a document, an image, or has a particular file extension.
4. Typical routing:
   - Software behavior, repository / module responsibilities, execution paths, and implementation facts: `code`.
   - Requirements, intended behavior, design rationale, constraints, assumptions, and verification intent: `spec-design`.
   - A material comparison across design intent, implementation, tests, or multiple Source boundaries: the relevant domain Profile(s) plus `architecture-synthesis`.
5. Treat `architecture-synthesis` as an additional synthesis lens, not a standalone domain Profile. Activate it only when at least two distinct Source boundaries or knowledge perspectives must be related, and pair it with the relevant domain Profile(s).
6. Load the selected Profile documents and verify that each document's frontmatter `profile_id` exactly matches the selected ID. Record the selected Profile IDs in the Analysis Plan and the task(s) that actually apply them.
7. If the task is materially ambiguous between different knowledge objectives, ask one focused clarification. Otherwise choose the narrowest defensible Profile set and disclose it.
8. Do not silently substitute a different Profile when the requested perspective is unsupported.

### 1. Validate Sources and Adapter capability

For each selected Source:

1. Resolve its stable Source ID, Adapter identity, access state, and exact immutable Revision ID through the responsible Adapter. A mutable branch, tag, filename, title, URL, or checkout path is not an immutable revision.
2. Confirm that the Adapter can perform the required operations from `docs/source-model.md`: bounded reads, exact locator creation / reopening, and explicit limitation reporting. Check optional search, structured extraction, or revision comparison only when the task needs them.
3. Reuse an Init Discovery Snapshot only when Source identity, Adapter, immutable Revision ID, locator semantics, and relevant access state still match.
4. Treat discovery results, filenames, directory names, titles, headings, symbols, and diagram labels as navigation hints, not behavioral or design evidence.
5. Read applicable source instructions through the Adapter. For Git Sources, read applicable `AGENTS.md` instructions at their recorded paths; do not assume this convention applies to other Adapter types.
6. If the Snapshot is missing or stale, perform only the targeted discovery needed for this task and record why. Do not rebuild an exhaustive source inventory.
7. If a Source is dirty, mismatched, inaccessible, or cannot reopen its pinned revision, stop evidence analysis for that Source. Do not cite uncommitted changes as evidence for a pinned revision.

A Git Source may contain many kinds of files, but the Git Adapter does not guarantee that every embedded, binary, rendered, or structured asset can be interpreted. Use only source units that the host can actually inspect and the Adapter can locate reproducibly. Record unsupported units and their impact; do not imply they were covered.

### 2. Build one compact Analysis Plan

Create one Analysis Plan for the Ingest run.

- Define tasks by distinct knowledge objectives, not by Source count, Profile count, directories, files, or entities.
- A task may include one or more Source IDs / immutable Revision IDs and one or more Profile IDs when they jointly answer the same objective.
- Keep different evidence perspectives distinct within a task. For example, specified behavior and observed implementation remain separate Claims even when compared.
- Split tasks only for independent objectives, materially different acceptance criteria, or an unmanageable scope.
- If a task needs multiple fields, a structured comparison, or relationship tracing, derive a task-local extraction contract. Otherwise the objective and acceptance criteria are enough.
- Use Profile first-pass questions as prompts, not mandatory headings or exhaustive checklists.

Each task records its objective, applicable Profile IDs, participating Source IDs / immutable Revision IDs, relevant source scope, exclusions, dependencies, acceptance criteria, status, output references, and next action.

### 3. Execute bounded, Profile-guided analysis

For each task:

1. Build a minimal working context from applicable instructions, matching Init Snapshot entries, accepted Wiki knowledge, the task objective, selected Profile guidance, and only required source inputs.
2. Use the Adapter's bounded search / discovery when available. Treat search results as navigation hints until the original source units are read.
3. Read the smallest useful logical units for the selected Profile and task. These may include source sections, requirements, tables, diagrams, code declarations / implementations, configurations, tests, or other Adapter-exposed structures; do not assume every Adapter exposes all of them.
4. Expand the read scope only when current evidence shows that additional source units are needed to meet acceptance criteria.
5. Record exact Adapter-defined locators, Source IDs, and immutable Revision IDs while inspecting. If output is truncated, inspect the missing range; never cite truncated output as complete evidence.
6. Preserve parser / extractor / renderer provenance and warnings when transformed views materially affect the locator or observation.
7. Keep Profile-specific reasoning separate. Do not import Code Profile assumptions into Spec / Design analysis or vice versa.
8. For multi-Profile or multi-Source synthesis, first establish the Claims and Evidence for each perspective independently. Then use `architecture-synthesis` to test only the relationships required by the task. Verify both sides where possible; otherwise record the gap, contradiction, or unresolved endpoint.
9. Stop when acceptance criteria are met. Do not expand into exhaustive inventories or unrelated engineering concerns. Create a focused follow-up task for a genuinely separate objective.
10. Persist completed findings in canonical Profile-appropriate pages and shared Claim / Evidence records. Create an optional Task Record only when partial / blocked / interrupted findings or a complex task-local extraction contract cannot be represented adequately in the Analysis Plan and canonical outputs.

Use atomic Claims for material factual statements, not every sentence or navigation hint. Inferred Claims require explicit reasoning. Unknowns require a concrete gap. Preserve normative strength, applicability, uncertainty, conflicts, and the difference between design intent, observed implementation, and test results.

### 4. Persist Profile-appropriate knowledge

1. Follow the selected Profile guidance for page organization. Do not default to a repository overview unless the Code Profile is active and a repository-level overview is useful.
2. Prefer extending a relevant existing page over creating a new page. Create additional pages only when the task, evidence, and future navigation justify durable value.
3. Do not force all Profiles into a common set of domain entities. Keep optional Profile concepts optional and one-off attributes in ordinary prose or task-local structures.
4. Split material factual statements into atomic Claims and map them to Evidence v2 records containing Source ID, immutable Revision ID, Adapter-defined locator, evidence type, status, and the supports / contradicts / qualifies relationship.
5. Update Page-Source Map entries only for pages and Sources actually inspected. Preserve accepted content, human edits, and existing history.
6. Synchronize the Wiki index and contextual links. Complete the Analysis Plan run summary, gaps / next actions, and observed operation event before freezing the candidate.
7. Produce a candidate Change Set and return its exact diff / evidence package to the orchestrator. Ingest does not self-approve, publish, or bypass the required Lint / AI Review gate.

## Interruption and continuation

If interrupted, mark incomplete tasks `partial` or `blocked` and record the exact next action in the Analysis Plan. Save a partial Task Record only when verified findings or continuation details cannot be preserved in canonical outputs and the Plan. Resume only after revalidating all participating Source revisions and the Wiki base / candidate revision.

## Required outputs

- Selected Profile IDs and participating Source IDs / immutable Revision IDs.
- Reused Init Snapshot references or concise, targeted discovery refreshes with reasons.
- One Analysis Plan with bounded knowledge tasks, acceptance criteria, statuses, outputs, gaps, and next actions.
- Profile-appropriate Wiki pages and only-when-needed cross-Source / cross-Profile synthesis.
- Atomic Claims and exact Evidence v2 records for material facts.
- Page-Source Map entries for pages and Sources actually inspected.
- Updated index and contextual links.
- Completed Analysis Plan run summary, candidate Change Set, and proposed Wiki diff.
- Explicitly reported inaccessible Sources, unsupported structures, uninspected scope, extraction warnings, conflicts, and remaining unknowns.

## Failure behavior

Follow `docs/failure-handling.md`. Report inaccessible Sources, revision mismatches, unsupported Adapter operations, unresolvable locators, truncated reads, unresolved conflicts, and partial scope honestly. Do not summarize only a README, title, or small subset of source units and claim the entire declared scope was understood.

## Prohibited shortcuts

- Do not bulk-read an entire repository, document set, or Source into one context.
- Do not repeat full discovery when a matching Init Snapshot is available.
- Do not treat filenames, titles, headings, directory structure, symbols, build dependencies, comments, or diagram proximity alone as evidence of meaning.
- Do not create mandatory domain inventories or one-task-per-Source / Profile / entity breakdowns.
- Do not infer implementation from design intent, design intent from implementation, or test success from a test plan.
- Do not invent unsupported architecture, behavior, ownership, relationships, ordering, or source coverage.
- Do not copy secrets or sensitive payloads into Wiki pages or evidence excerpts.
- Do not overwrite human-authored content or self-approve the candidate.
