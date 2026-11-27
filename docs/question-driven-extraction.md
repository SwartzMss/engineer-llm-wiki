# Question-Driven Knowledge Extraction

## 1. Purpose

The AI should not populate a large, predefined set of Wiki fields before it knows what engineering problem needs to be understood.

Instead, derive a small **Task-Specific Extraction Contract** from each question. Use it to guide source discovery, evidence collection, and the shape of the answer or Wiki update.

This contract is local to one task. It is not a new global entity schema and does not change the canonical Core Schema by itself.

## 2. Operating loop

1. **Interpret the question.** Identify the engineering concern and what a useful, verifiable answer must contain.
2. **Resolve scope.** Identify the relevant Repository, pinned source revision, and existing Wiki pages. Add other scope only when the question requires it.
3. **Derive task fields.** Select only the attributes and relationships required to answer the question.
4. **Inspect sources.** Search first, then read bounded source ranges, configuration, tests, and counterpart implementations as needed.
5. **Record findings.** Create atomic Claims and exact Evidence. Mark inference, unknowns, conflicts, and limits explicitly.
6. **Answer or persist.** A normal Query returns a source-grounded answer without modifying the Wiki. Ingest / authorized Update writes durable candidate knowledge through the existing quality gates.
7. **Reassess reuse.** If the same structured information is repeatedly needed, consider proposing a reusable Schema Extension.

## 3. Task-Specific Extraction Contract

Create this contract inside an Analysis Task when the task needs multiple attributes, a structured comparison, or a relationship trace. For a simple question, the objective and acceptance criteria may be enough.

| Item | Meaning |
|---|---|
| Question / objective | The exact engineering question being answered |
| Scope | Repository, source revision, and allowed paths; optional entities only when relevant |
| Required fields | Only attributes needed to answer this question |
| Field semantics | Meaning, expected value type / unit, and acceptable values when relevant |
| Evidence rule | What source or test evidence is needed to support each field |
| Relationships | Only endpoints and relation types that must be checked |
| Exclusions | Similar-looking concerns that are explicitly out of scope |
| Acceptance criteria | Observable conditions that make this task complete |

Example task-local field set for a startup question:

| Field | Meaning | Type | Evidence required |
|---|---|---|---|
| trigger | What starts the process | string / event | service definition or caller |
| entry_point | Initial executable/function | symbol + source locator | executable metadata and implementation |
| init_order | Ordered initialization steps | ordered list | source path proving each step and ordering |
| ready_condition | How readiness is declared | condition | state transition, IPC, or test evidence |
| failure_path | What happens when initialization fails | structured steps | error path and recovery evidence |

A concurrency question would derive a different field set, such as shared resource, owner, concurrent actors, synchronization primitive, critical section, lifetime, and unresolved race conditions. Do not carry startup fields into that task unless relevant.

A field marked required in this contract is required **for this task only**. If source evidence is unavailable, record Unknown / Partial with the exact gap; never fabricate a value to satisfy the contract.

## 4. How to persist task-specific findings

- Prefer extending the most relevant repository or module page.
- Use ordinary prose, tables, or a small structured block for one-off attributes. Do not create a new global entity or canonical field for every question.
- Use Claims for material factual statements and Evidence for exact source provenance.
- Create an Interface, Workflow, Module, Code Relation, Diagram, Platform Profile, or ADR structure only when its reuse, scope, or downstream consumers justify it.
- Do not create empty pages, empty sections, null-valued placeholders, or exhaustive inventories merely because a template contains those headings.
- Preserve unknowns and unresolved relationships. A field absent because it is irrelevant is not the same as a field that was investigated and found Unknown.

## 5. Schema Extension promotion

A task-local field may be proposed as a reusable Schema Extension only when all of the following are true:

1. Its meaning and value type are stable and unambiguous.
2. It recurs across multiple independent questions / repositories, or a real downstream consumer needs machine-readable consistency.
3. It can be extracted and verified reproducibly from source evidence.
4. Its absence, unknown state, profile scope, and versioning behavior are defined.
5. The extension adds value beyond a Claim, a page section, or an existing relation.
6. The proposal includes compatibility, migration, and Lint implications.

Do not silently change the global schema during Query or Ingest. Record a schema proposal in the Analysis Plan or Ingest run summary and submit it through an explicit reviewed change. One-off task fields remain task-local.

## 6. Stage responsibilities

- **Init:** build the pinned source inventory, mappings, and Wiki skeleton. Do not derive deep domain fields or populate every extension.
- **Ingest:** create the repository-level baseline and execute bounded tasks. A user question is not required: the AI derives baseline questions from the selected repository or user question—responsibility/boundary, implementing repositories, evident entry point, known Profile applicability, and material unknowns. This is repository-first, question-driven knowledge production, not an instruction to wait for a user prompt. Add deeper questions only when the Process evidence or selected scope makes them material; do not automatically expand into startup, concurrency, IPC, security, deployment, or data-flow analysis. Each task derives its own extraction contract where useful.
- **Query:** use accepted Wiki knowledge first. If it is insufficient and the pinned source is available, perform bounded read-only source inspection guided by a task-local contract; do not write Wiki files.
- **Ingest:** for a multi-repository question, add a bounded synthesis task to the same Analysis Plan and inspect only the repositories, interfaces, and relationships needed to answer it. Do not create a separate stage or a full architecture catalog.
- **Update / Query Capture:** persist only explicitly requested findings, using the existing Claim/Evidence and review workflow. Reuse existing schema; propose an extension separately if needed.

## 7. Quality invariants

Question-driven extraction changes **what gets extracted**, not the standard of evidence:

- Every material factual statement remains atomic, scoped, and traceable.
- Verified claims require evidence that supports the exact wording.
- Inferred claims expose reasoning and assumptions.
- Unknowns identify the missing source, profile, or test.
- Claims scoped to different variants or configurations are not generalized from one inspected profile.
- Build dependencies, runtime dependencies, IPC, and startup ordering remain distinct.
- Candidate knowledge remains unpublished until the existing Lint, independent Review, Human Approval, and Publication gates pass.
