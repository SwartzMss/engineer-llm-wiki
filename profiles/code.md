---
profile_id: code
---

# Code Knowledge Profile

## Purpose

Explain what a software repository or selected code scope does, how its important responsibilities are organized, and how the main behavior is implemented.

This Profile defines domain reasoning only. Source identity, revision resolution, reads, and locators belong to the selected Source Adapter. The current executable Code workflow uses the Git Adapter.

## When to apply

Select this Profile when the expected answer is primarily about software behavior or implementation, for example:

- Understanding a repository, subsystem, or module from a new reader's perspective.
- Explaining the main execution path, data path, interfaces, or component boundaries.
- Understanding how a requirement or design is implemented in code, while keeping design intent distinct from observed implementation.
- Investigating a code-level question that needs bounded source inspection.

The presence of code files or a Git source alone does not require this Profile. Select it because the task asks for code or implementation knowledge.

## First-pass questions

Start with the few questions needed to build a useful mental model:

- What problem does this repository or scope solve, and who or what uses it?
- What are its major responsibilities and boundaries?
- Where does execution or data entry begin?
- What are the main execution and data paths?
- Which components, interfaces, or dependencies are important to those paths?
- Which configuration, build, platform, or deployment variants materially change the behavior?
- What remains unknown or needs a focused follow-up?

These are prompts, not mandatory headings. Derive better questions from the actual source and user objective.

## Analysis guidance

For a general first-pass Ingest:

- Normally create one baseline understanding task per selected repository.
- If the objective genuinely spans repositories, add one bounded synthesis task to the same Analysis Plan. Do not create a task per directory, file, function, or possible engineering topic.
- Use the first-pass questions above as prompts, not mandatory headings. Stop when the repository-level explanation or task acceptance criteria are met.

For bounded source discovery and reading:

- Search for relevant entry points, symbols, APIs, registrations, configuration keys, callers, and tests before opening implementation files.
- Read the smallest useful logical units: implementation, declarations / types, necessary caller / callee context, configuration, maintained documentation, and tests as needed.
- Follow state transitions, resource ownership, concurrency, and error paths only when they materially explain the behavior or satisfy the task.
- Expand the read scope only when current evidence shows additional source units are needed.
- For multi-repository tasks, verify material cross-repository relationships against evidence from both sides where available. Keep build dependencies, runtime behavior, interfaces, data flow, and ownership distinct; state inaccessible counterparts or unresolved direction explicitly.

## Interpretation rules

- Distinguish declared interfaces from interfaces actually used at runtime.
- Distinguish build dependencies, runtime dependencies, data flow, and ownership.
- Do not infer runtime behavior from directory names, target names, symbol names, or diagrams alone.
- A test proves only what its assertion, setup, and executed configuration demonstrate.
- Scope behavior to the inspected revision and applicable configuration / platform variants.
- Keep observed implementation separate from specified or intended behavior.
- Treat documentation inside a repository as supporting source material; do not silently convert normative statements into implementation facts.

## Knowledge organization

Use the [Code-specific page organization](../docs/wiki-schema.md):

- One repository overview is the default human-readable entry point for a selected repository.
- Add Module, Component, Interface, Workflow, Configuration Variant, Relation, or Diagram pages only when the task and evidence justify durable value.
- Keep one-off details as Claims on the most relevant existing page.
- Do not create exhaustive symbol, file, function, or entity inventories.

## Explicit exclusions

Do not default to exhaustive function inventories, AST extraction, call graphs, security audits, complete dependency graphs, or every possible engineering concern. Deeper analysis is question-driven and must materially improve the answer.
