---
profile_id: architecture-synthesis
---

# Architecture Synthesis Profile

## Purpose

Explain how multiple sources or knowledge perspectives describe the boundaries, responsibilities, interactions, and lifecycle of an engineering system.

This is a synthesis lens over evidence already obtained through the relevant Source Adapters and domain Profiles. It is not a replacement for them and does not make unsupported sources equivalent.

## Current execution status

The shared `skills/wiki-ingest/SKILL.md`, `skills/wiki-query/SKILL.md`, and `skills/wiki-update/SKILL.md` can apply this Profile inside a bounded task when the objective requires synthesis across selected Sources or domain Profiles. `skills/wiki-lint/SKILL.md` reviews the declared combined scope. Current Source Adapter support is limited to Git-backed Sources, and every participating source unit must be readable and locatable at its pinned revision. Non-Git Source support is not implemented.

## When to apply

Select this Profile only when the user's objective genuinely requires comparison or synthesis across sources or perspectives, such as:

- Comparing specified design intent with observed code behavior.
- Explaining a system boundary across multiple repositories or independently managed sources.
- Tracing a contract across design, interface declaration, implementation, tests, and deployment evidence.
- Identifying mismatches, missing links, or unresolved ownership across source boundaries.

Do not activate it for an ordinary single-source explanation merely because multiple files or repositories are present.

## Synthesis procedure

1. Identify the minimum participating Sources and the relevant domain Profile for each perspective.
2. Resolve and inspect each Source independently through its responsible Adapter.
3. Preserve source-specific Claims and their exact Evidence before synthesizing.
4. State the relationship being tested, its direction, applicability, and expected evidence on each side.
5. Connect the Claims only when the relationship is supported. Otherwise record a gap, uncertainty, or contradiction.
6. Summarize the system-level view without erasing disagreements or source boundaries.

## Interpretation rules

- Keep design intent, observed implementation, declared interface contracts, test behavior, and deployment configuration as distinct evidence perspectives.
- A requirement does not prove implementation; implementation does not establish design intent; a test proves only its tested setup and assertion.
- Do not infer conformance from similar names, matching diagrams, or superficial structural resemblance.
- Distinguish build-time dependency, runtime dependency, communication, data flow, ownership, and lifecycle ordering.
- A contradiction is a finding, not permission to select the most plausible source. Escalate material authority or applicability decisions to a human.
- Every synthesized relationship must be traceable to the original Claims and Evidence on both sides where available.

## Optional relationship vocabulary

Relationships such as implements, conforms_to, realizes, depends_on, communicates_with, differs_from, and contradicts may be useful. Their meaning and direction must be defined for the task; this list is not a global enum or a mandatory schema.

## Explicit exclusions

Do not create a new system inventory, architecture graph, universal relationship taxonomy, or separate Integrate stage by default. Synthesis belongs inside the bounded Ingest task that needs it and uses the shared Wiki Core lifecycle.
