# Knowledge Profile Contract

## 1. Purpose

A Knowledge Profile defines how the Wiki should understand a class of engineering questions. It supplies a domain-reasoning lens, not a source parser, workflow engine, or separate Wiki implementation.

Profiles are reusable instruction documents under `profiles/`. A Skill loads only the Profile guidance needed for the task. A Profile is not itself an independently invokable Skill and does not require an API, plugin, service, or runtime.

The stable `profile_id` in each Profile document identifies that guidance for routing and run reporting. It is not a Source ID, Claim field, Evidence field, or new global Wiki Schema record.

## 2. Profile boundary

A Knowledge Profile may define:

- The questions and explanatory perspectives useful for its domain.
- Optional concepts and relationship meanings.
- Evidence interpretation rules and common ambiguity traps.
- Task-specific extraction guidance and acceptance criteria.
- Optional page organization conventions when they materially improve navigation.

A Profile must not:

- Own source identity, revision resolution, access control, parsing, or locator resolution.
- Require every listed concept, page, or field on every run.
- Introduce a large global schema for one-off questions.
- Duplicate the shared Claim / Evidence / Source Manifest / Page-Source Map model.
- Treat a source title, filename, directory, or diagram label as proof of domain meaning.
- Override the Source Adapter's access, revision, or locator guarantees.
- Claim executable capability merely because a Profile guidance file exists.

The user's expected answer and inspected evidence determine which Profile is useful. Source type or file extension alone does not select a Profile.

## 3. Profile selection

Select Profiles by the knowledge objective, not by the storage or file format of the source.

1. Interpret the user's question and the kind of answer that would satisfy it.
2. Identify the relevant Sources and verify that their required Adapters can resolve and inspect them.
3. Select the smallest Profile set whose reasoning rules cover the requested answer.
4. Check the execution status of each selected Profile and the Skills / Adapters available in the current environment.
5. Load only the selected Profile documents. Keep all other Profile concepts inactive.
6. If a requested Profile is documented but has no executable workflow, report that limitation. Do not silently substitute another Profile or claim equivalent coverage.
7. If the task is materially ambiguous between different knowledge objectives, ask one focused clarification. Otherwise select the narrowest reasonable Profile and disclose the selection.

Examples:

- "What does this repository do and how does its main path work?" selects `code`.
- "What does this design require, and what constraints apply?" selects `spec-design`, regardless of the source's file format or representation.
- "Does the implementation match the specified design?" selects the relevant domain Profiles plus `architecture-synthesis`, provided the required Sources and execution paths are available.

## 4. Profile composition

A task may use one Profile or combine several when the question requires it. The relationship is many-to-many:

- One Profile may interpret evidence from multiple Source types.
- One Source may be interpreted through multiple Profiles.
- A Source Adapter does not imply a Profile, and a Profile does not imply an Adapter.

When composing Profiles:

- Keep Claims from different perspectives distinct until their relationship is established.
- Preserve each Claim's Source ID, immutable Revision ID, and Adapter-defined Locator.
- Connect Claims only through task-relevant, evidence-backed relationships.
- Record contradictions, applicability differences, and missing evidence rather than flattening them into a single statement.
- Use Architecture Synthesis only when cross-source or cross-perspective reasoning is material; it is not a mandatory stage.

## 5. Activation and workflow boundaries

- **Init** is Profile-neutral. It establishes source identity, revisions, access, and navigation hints; it does not select a domain Profile or create domain Claims.
- **Ingest** selects and applies the smallest supported Profile set for the task. It records the selected `profile_id` values in the Analysis Plan and applies the relevant Profile to each task.
- **Query** follows the Profile scope of the accepted knowledge being queried. It may use source inspection only through an available Adapter and the selected Profile's interpretation rules.
- **Update** preserves the Profile scope of affected knowledge. It does not silently reclassify existing Claims under another Profile.
- **Lint / AI Review** evaluates completeness and correctness against the declared Source / Profile / question scope. It does not require optional concepts from inactive Profiles.

Profile IDs may be recorded in existing run plans and reports as descriptive scope. Do not add Profile fields to the Source Manifest, Evidence, Page-Source Map, or shared Claim envelope solely to record Profile selection.

## 6. Available Profiles

| Profile ID | Guidance | Purpose | Current execution status |
|---|---|---|---|
| `code` | [Code Knowledge Profile](../profiles/code.md) | Understand software purpose, boundaries, main paths, and implementation | Executable through `wiki-ingest`, Code Query / Update, and `wiki-lint` with the Git Adapter |
| `spec-design` | [Spec / Design Knowledge Profile](../profiles/spec-design.md) | Understand requirements, design intent, rationale, constraints, and verification intent | Executable through `wiki-ingest` and `wiki-lint` when the Git Adapter / host can read and locate the selected source units; Query / Update remain Code-specific |
| `architecture-synthesis` | [Architecture Synthesis Profile](../profiles/architecture-synthesis.md) | Compare and synthesize evidence across sources and domain perspectives | Executable within `wiki-ingest` and `wiki-lint` for supported Git-backed Sources and selected domain Profiles |

A Profile is executable only within the workflow routes that explicitly load it and only when the selected Source Adapter can read and reopen the required source units. The current Adapter is Git; external non-Git Sources and unsupported binary / structured units remain unavailable. Query and Update are still Code-specific.

## 7. Shared knowledge model

All Profiles use the same Wiki Core:

- **Page** explains a useful scope or question.
- **Claim** records one atomic, scoped statement.
- **Evidence** records the exact source revision and locator.
- **Source Manifest** records source identity and revision history.
- **Page-Source Map** records page / Claim dependencies on Evidence.
- **Change Set** records the candidate knowledge change and its review boundary.

A Profile may suggest an optional concept or relation, but it does not create a separate storage engine or evidence system. If a concept is needed only once, keep it in page prose or a task-local extraction contract.

## 8. Question-driven Profile evolution

A task-local field or concept may be proposed for shared schema only when:

1. Its meaning and value type are stable.
2. It recurs across independent questions or Sources, or a real downstream consumer needs it.
3. Its extraction and evidence rules can be stated clearly.
4. Unknown, not-applicable, stale, and conflicting states are defined where relevant.
5. It adds value beyond an ordinary Claim, page section, or existing relationship.
6. Versioning, compatibility, migration, and Lint implications are understood.

Do not modify the global schema silently during Ingest or Query. Record a proposal and review it separately. Prefer the smallest model that preserves evidence and answers real questions.

## 9. Cross-Profile consistency

When two Profiles describe the same system from different perspectives:

- Keep design intent and observed implementation as different Claims.
- Keep source revisions and locators attached to each Claim.
- Do not infer implementation from a requirement or design from implementation alone.
- Record contradictions and applicability boundaries explicitly.
- Use tests as evidence only for what the tested configuration and assertion demonstrate.
- Request human resolution when a conflict changes an engineering decision.

Cross-Profile synthesis happens inside the bounded Ingest task that needs it. It does not require a separate Integrate Skill or a separate Wiki.
