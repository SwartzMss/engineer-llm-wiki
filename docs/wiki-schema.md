> **Scope:** This document defines common Wiki Page metadata and the default page-organization convention for the [Code Knowledge Profile](../profiles/code.md). It does not prescribe page layout for other Profiles; their organization belongs in their own Profile guidance. Shared Source Manifest, Evidence, and Page-Source Map records follow [Source Model](source-model.md) and [Claim / Evidence Model](claim-evidence-model.md).

# Wiki Page Schema and Code Profile Organization

## 1. Purpose

This document defines the minimum stable Page metadata and mapping conventions; it is not a checklist of everything an AI must extract. Page organization is Profile-specific. The following repository-oriented layout applies only when the Code Profile is selected, while the shared provenance model remains source-neutral:

- Source Manifest records logical Source identity and exact inspected revisions; a separate repository inventory page is not required by default.
- The repository's `overview.md` is the default human-readable entry point; other Pages explain useful, task-relevant parts of that repository.
- Claim captures one atomic, reviewable fact or inference.
- Evidence identifies the exact source location supporting or challenging a Claim.
- Page-Source Map connects knowledge pages to Adapter-defined source locators and immutable revisions for incremental updates.

Do not require a predeclared domain-specific entity taxonomy or architecture hierarchy. Optional concepts are created only when the repository and question make them useful. Optional pages use the common page metadata and evidence model; derive their content structure from the actual question and source material. Dedicated templates are not required.

## 2. Core knowledge records

| Type | Identity | Purpose |
|---|---|---|
| Source | `source_id` | Source Manifest entry identifying a logical source and its immutable revisions |
| Page | `page_id` | Human-readable explanation of knowledge for the active Profile; page organization is Profile-defined |
| Claim | `claim_id` | One atomic, scoped, reviewable statement |
| Evidence | `evidence_id` | Exact source locator at a pinned revision |

Optional extensions:

| Type | Create when |
|---|---|
| Module / Component | A stable code boundary helps explain or navigate the repository |
| Interface | A reusable contract between components or external systems matters |
| Workflow | A multi-step lifecycle or execution sequence is relevant and evidenced |
| Configuration Variant | A build, runtime, or deployment configuration materially changes the behavior or answer |
| Code Relation | A code relationship is worth reusing or querying |
| Diagram | A visual explanation materially improves understanding and every important edge has evidence |
| Architecture Decision | An actual engineering decision and rationale are known |

A directory, build target, executable, or repository name does not automatically become a knowledge entity. Keep one-off details as Claims on an existing page.

## 3. Initialization and analysis

For the Code Profile, Init records Git Source identity, working-tree state, full commit SHA, relevant submodule pins, and useful navigation hints in the Source Manifest and Initialization Report. It does not create a separate Repository Inventory Page or identify all runtime components, modules, functions, or relationships.

Ingest builds a useful first explanation of the selected repository or requested scope in its `overview.md` page. It should answer, as applicable:

- What is this repository for?
- What are its major parts and how are they organized?
- Where does execution or data entry begin?
- What are the main responsibilities and boundaries visible in the code?
- How do the important paths work at a high level?
- What are the important dependencies, interfaces, configuration points, and limitations?
- What remains unknown or needs deeper investigation?

These are guiding questions, not mandatory headings. Skip any question that is irrelevant or unsupported. The AI may derive better questions from the actual repository and user intent.

Completeness is relative to the declared Source / Profile / task scope and acceptance criteria. There is no requirement to enumerate every component, directory, file, function, or engineering topic.

## 4. Task-specific extraction

Derive a task-specific extraction contract only when multiple attributes, a comparison, or relationship tracing genuinely needs one. It may define:

- question and scope;
- fields needed to answer the question;
- evidence required for each field;
- relationships to verify;
- exclusions and acceptance criteria.

The contract is local to the task. It does not automatically add fields to the global schema.

## 5. Relationships

Represent a relationship only when it matters to the question or must be reused. A relationship needs stable endpoints, a precise type and direction, evidence references, and an honest status.

Examples include code-level `calls`, `contains`, `depends_on`, `implements`, data `reads` / `writes`, runtime `communicates_with`, and build `build_depends_on`. Use distinct relationship types where semantics differ. Do not infer runtime behavior from build graphs or directory layout.

Optional scope details such as repository, module, configuration, or revision are included only when relevant.

## 6. Page metadata

Every substantive page has a small common frontmatter envelope:

- `id`: stable page ID;
- `title`: human-readable title;
- `type`: page type;
- `content_status`: candidate / accepted / stale / superseded;
- `change_id`: owning candidate Change Set;
- `source_manifest_version`: Source Manifest schema version;
- `source_revisions`: Source IDs and immutable Revision IDs actually used.

Conditional fields:
- `claim_ids`: Claims used by the page;
- `last_reviewed`: when available;
- optional entity IDs only when the page represents that entity.

Do not add null-valued placeholders for fields that do not apply. Use Simplified Chinese for human-readable content and canonical English for keys, IDs, symbols, and enums.

Root AGENTS.md, wiki/index.md, and wiki/log.md are administrative files and are validated under docs/wiki-maintenance.md, not as knowledge pages.

## 7. Claim and Evidence

Every material factual statement must be represented by an atomic Claim and linked to source Evidence.

A Claim minimally records:
- `claim_id`, `statement`;
- `scope_type` and `scope_id` (normally source or page; optional Profile-defined scope when useful);
- `status`;
- `evidence_refs` with supports / contradicts / qualifies.

Inferred Claims include reasoning and relevant assumptions. Unknowns identify the missing evidence or unresolved question. Stale and contradicted Claims must not be presented as current facts.

Evidence minimally identifies `evidence_id`, `source_id`, `revision_id`, an Adapter-defined locator, `evidence_type`, and `status`. Do not add source-specific aliases such as `repository_id`, `commit`, or top-level `path` to the shared Evidence envelope.

Evidence excerpts are optional and must be short and redacted when necessary. External analyzer provenance is conditional and never replaces original source provenance.

## 8. Page-Source Map

Every substantive page has one Page-Source Map entry:

- `page_id`, `path`, `page_type`, `content_status`;
- Claim IDs used by the page;
- source refs with Source ID, Revision ID, Evidence IDs, and any required Adapter-defined dependency locators.

Record only inspected dependencies. Do not invent repository-wide dependencies. A missing or incomplete map makes impact analysis PARTIAL.

## 9. Incremental update

When a source changes:

1. Ask its Adapter to compare immutable revisions and return changed source-native locators.
2. Map those locators through Evidence and Page-Source Map to affected Claims and pages.
3. Mark affected Evidence stale and Claims stale until revalidated.
4. Reinspect the changed source and necessary surrounding context.
5. Update only affected pages and preserve unrelated human edits.
6. Rerun the complete Lint Skill, including its AI Review phase.
7. Require a new human decision for the new candidate snapshot.

If the Adapter cannot map changes reliably, mark impact scope unknown and broaden review conservatively.
