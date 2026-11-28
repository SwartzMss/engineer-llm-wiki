---
profile_id: spec-design
---

# Spec / Design Knowledge Profile

## Purpose

Explain what an engineering system is required or intended to do, why it is designed that way, which constraints and assumptions shape it, and what its source material actually states.

This Profile is source-format-neutral. It can interpret any source that an available Adapter can read and locate; it does not prescribe a file-format allowlist or parser.

## Current execution status

The shared `skills/wiki-ingest/SKILL.md`, `skills/wiki-query/SKILL.md`, `skills/wiki-update/SKILL.md`, and `skills/wiki-lint/SKILL.md` can execute or review this Profile when the task objective requires it. Current source access is limited to the Git Adapter. A selected source unit is in scope only when the host can actually read it and the Adapter can create and reopen its locator at the pinned revision. This does not guarantee support for every binary, embedded, or structured format.

## When to apply

Select this Profile when the expected answer is primarily about:

- System requirements, intended behavior, or design rationale.
- Responsibilities and boundaries described by design material.
- Interfaces, workflows, constraints, assumptions, variants, and dependencies.
- Verification intent, acceptance criteria, and unresolved specification gaps.
- Conflicts or ambiguity among design sources.

Do not select it merely because a source happens to be a document or diagram. The task's knowledge objective determines Profile selection.

## First-pass questions

Start from the perspective of a reader who has not seen the source set:

- What system, product, or scope do these materials describe?
- What problem or need is being addressed?
- What is required, intended, recommended, or explicitly out of scope?
- What is the proposed high-level solution and why?
- What are the important responsibilities, boundaries, interfaces, and workflows?
- Which constraints, variants, assumptions, and dependencies affect the design?
- How is the design expected to be verified?
- Which statements conflict, remain ambiguous, or lack supporting detail?

These are prompts, not a mandatory checklist or page outline. Follow the user's question and the evidence.

## Interpretation rules

- Preserve normative strength: distinguish mandatory requirements, recommendations, permissions, examples, and explanatory rationale.
- Keep requirement, rationale, design proposal, implementation observation, and test result as distinct kinds of statements.
- A design diagram may be normative, illustrative, partial, or stale. Establish its stated role before treating its edges or labels as design commitments.
- A verification plan or test requirement does not prove that a test was executed or passed.
- Do not infer missing behavior, interface semantics, ownership, or ordering from titles, numbering, visual proximity, or naming conventions alone.
- Preserve source conflicts and applicability boundaries. Do not choose an authority unless the source set or an explicit human decision establishes precedence.

## Optional concepts

Requirement, System, Design, Component, Interface, Workflow, Constraint, Assumption, Verification, and Diagram are optional concepts. Create or structure them only when the question, reuse value, and source evidence justify it.

## Explicit exclusions

This Profile does not parse source files, select an Adapter, establish source revisions, or define a mandatory requirements schema. It does not claim that intended behavior has been implemented or verified.
