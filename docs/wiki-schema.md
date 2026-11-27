# Wiki Schema

## 1. Purpose

The Wiki Schema defines the minimum stable storage contract. It is not a checklist of everything an AI must extract.

Default to a repository-first model:

- Repository identifies the source codebase and exact inspected revision.
- Page explains a useful part of that repository.
- Claim captures one atomic, reviewable fact or inference.
- Evidence identifies the exact source location supporting or challenging a Claim.
- Page-Source Map connects knowledge pages to source paths and revisions for incremental updates.

Do not require a Process, System, Platform Profile, Module, Interface, Workflow, or Diagram. These are optional concepts, created only when the repository and question make them useful. Optional pages use the common page metadata and evidence model; derive their content structure from the actual question and source material. Dedicated templates are not required.

## 2. Core knowledge records

| Type | Identity | Purpose |
|---|---|---|
| Repository | `repository_id` | Source repository identity and pinned revision |
| Page | `page_id` | Human-readable explanation of repository knowledge |
| Claim | `claim_id` | One atomic, scoped, reviewable statement |
| Evidence | `evidence_id` | Exact source locator at a pinned revision |

Optional extensions:

| Type | Create when |
|---|---|
| Module / Component | A stable code boundary helps explain or navigate the repository |
| Process | The code demonstrably implements a distinct long-running process or service and that distinction matters |
| System | Several repositories or components must be synthesized into a larger architecture |
| Interface | A reusable contract between components or external systems matters |
| Workflow | A multi-step lifecycle or execution sequence is relevant and evidenced |
| Platform Profile | Different platform implementations materially affect the answer |
| Code Relation | A code relationship is worth reusing or querying |
| Diagram | A visual explanation materially improves understanding and every important edge has evidence |
| Architecture Decision | An actual engineering decision and rationale are known |

A directory, build target, executable, or repository name does not automatically become a knowledge entity. Keep one-off details as Claims on an existing page.

## 3. Initialization and analysis

Init records source repository identity, working-tree state, full commit SHA, submodule pins where applicable, and useful navigation hints. It does not need to identify all processes, services, modules, functions, or relationships.

Ingest builds a useful first explanation of the selected repository or requested scope. It should answer, as applicable:

- What is this repository for?
- What are its major parts and how are they organized?
- Where does execution or data entry begin?
- What are the main responsibilities and boundaries visible in the code?
- How do the important paths work at a high level?
- What are the important dependencies, interfaces, configuration points, and limitations?
- What remains unknown or needs deeper investigation?

These are guiding questions, not mandatory headings. Skip any question that is irrelevant or unsupported. The AI may derive better questions from the actual repository and user intent.

Completeness is relative to the declared repository/task scope and acceptance criteria. There is no requirement to enumerate every Process, directory, file, function, or engineering topic.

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

Optional scope fields such as repository, module, profile, or revision are included only when relevant.

## 6. Page metadata

Every substantive page has a small common frontmatter envelope:

- `id`: stable page ID;
- `title`: human-readable title;
- `type`: page type;
- `content_status`: candidate / accepted / stale / superseded;
- `change_id`: owning candidate Change Set;
- `source_manifest_version`: Source Manifest schema version;
- `source_revisions`: repository IDs and full commit SHAs actually used.

Conditional fields:
- `repository_id`: owning repository when the page is repository-specific;
- `claim_ids`: Claims used by the page;
- `last_reviewed`: when available;
- optional entity IDs only when the page represents that entity.

Do not add null-valued placeholders for fields that do not apply. Use Simplified Chinese for human-readable content and canonical English for keys, IDs, symbols, and enums.

Root AGENTS.md, wiki/index.md, and wiki/log.md are administrative files and are validated under docs/wiki-maintenance.md, not as knowledge pages.

## 7. Claim and Evidence

Every material factual statement must be represented by an atomic Claim and linked to source Evidence.

A Claim minimally records:
- `claim_id`, `statement`;
- `scope_type` and `scope_id` (normally repository or page; optional entity scope when useful);
- `status`;
- `evidence_refs` with supports / contradicts / qualifies.

Inferred Claims include reasoning and relevant assumptions. Unknowns identify the missing evidence or unresolved question. Stale and contradicted Claims must not be presented as current facts.

Evidence minimally identifies:
- `evidence_id`;
- `repository_id`, full `commit`, repository-relative `path`;
- exact `locator_type` and `locator`;
- `evidence_type` and `status`.

Evidence excerpts are optional and must be short and redacted when necessary. External analyzer provenance is conditional and never replaces original source provenance.

## 8. Page-Source Map

Every substantive page has one Page-Source Map entry:

- `page_id`, `path`, `page_type`, `content_status`;
- Claim IDs used by the page;
- source refs with repository ID, full commit SHA, relevant paths, and Evidence IDs.

Record only inspected dependencies. Do not invent repository-wide dependencies. A missing or incomplete map makes impact analysis PARTIAL.

## 9. Incremental update

When a source repository changes:

1. Compare old and new full commit SHAs.
2. Identify changed paths.
3. Find Evidence and Claims referencing those paths.
4. Mark affected Evidence stale and Claims stale until revalidated.
5. Traverse Page-Source Map dependencies to find affected pages.
6. Reinspect the changed source and necessary surrounding context.
7. Update only affected pages and preserve unrelated human edits.
8. Rerun applicable Lint and independent Review.
9. Require a new human decision for the new candidate snapshot.

If changed paths cannot be mapped reliably, mark impact scope unknown and broaden review conservatively.
