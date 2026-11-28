# Architecture Decision Records

## ADR-001: Skill/Prompt-first implementation

**Status:** Accepted for v0.1.0

Use portable Agent Skills and Prompts as the complete implementation form for the initial workflow. Keep each operation focused and reusable. Do not introduce a separate application runtime or orchestration framework in phase one.

## ADR-002: Process-centric knowledge model

**Status:** Superseded by ADR-027 for the default knowledge model; retained as history

Use Process as the primary knowledge entity and System as the cross-process synthesis layer. Repository and Process are distinct and have a many-to-many relationship. A repository may contain multiple processes; a process may span repositories.

## ADR-003: Atomic Platform Profiles

**Status:** Superseded by ADR-027 for the default knowledge model; retained as history

Phase-one profiles are qnx, android, and linux-tbox. Bind OS and known deployment context in each profile. Do not generate an unrestricted OS × product matrix. QNX and Android product context must be discovered from the real project; do not assume IVI or TBOX. Linux-TBOX is one bound profile.

Process-to-Profile applicability is separate from Repository inventory because processes in one repository may have different platform support.

## ADR-004: Defer AST

**Status:** Superseded by ADR-018

Original v0.1.0 decision: do not introduce Tree-sitter, Clang AST, or other AST extraction in the first Skill/Prompt-only iteration. ADR-018 through ADR-020 document a later Tree-sitter experiment; ADR-024 supersedes those parser decisions and removes the extractor from the current implementation. Clang AST and compiler-backed semantic analysis remain deferred.

## ADR-005: Include optional CMake Graphviz DOT

**Status:** Superseded by ADR-027; CMake DOT is not part of the current default workflow

Support CMake Graphviz DOT as optional build-target dependency evidence when CMake is used and a representative configuration can be generated. DOT does not prove runtime dependencies, IPC, startup ordering, or call relationships. Failure/unavailability must not block unrelated ingestion.

## ADR-006: Strict knowledge quality gate

**Status:** Superseded by ADR-029 for Review execution mode; source-evidence, Lint, and human-approval requirements remain accepted

Require source evidence, structural/provenance Lint, independent LLM review in a separate context, and human approval. BLOCKER or MAJOR findings prevent PASS. A numeric score cannot override critical factual/evidence failures. A missing required check is NOT RUN and blocks progression.

## ADR-007: Separate Private Engineering Wiki repository

**Status:** Accepted for v0.1.0

Store generated engineering knowledge in a separate Private Git repository. The source superproject remains the source of truth. Wiki updates are proposed as diffs and published only after human approval and explicit publication authorization.

## ADR-008: Separate knowledge and approval state domains

**Status:** Accepted for v0.1.0

Claim status, Evidence status, Change Set status, LLM Review decision, Human decision, and Publication status are independent. A verified claim is not necessarily approved; LLM PASS is not human approval; approval is not publication. See docs/state-machine.md.

## ADR-009: Atomic Claim-Evidence mapping

**Status:** Accepted for v0.1.0

Every material factual statement is an atomic Claim with explicit scope and links to specific Evidence records. Page-level bibliographies alone are insufficient. Evidence is pinned to repository, full commit SHA, path, locator, evidence type, and profile scope.

## ADR-010: Page-Source Map for incremental updates

**Status:** Accepted for v0.1.0

Maintain a reverse map from Wiki page to Claim IDs, source repositories/revisions/paths, and dependent pages. Source changes invalidate only affected claims/pages when impact can be demonstrated; otherwise broaden review conservatively.

## ADR-011: Approval binds to exact candidate snapshot

**Status:** Accepted for v0.1.0

Human approval binds to the exact candidate Wiki commit or diff digest, base commit, changed page scope, Source Manifest version/digest, relevant source revisions, Lint report, and AI Review report. Any material change invalidates approval. Publication is a separate explicitly authorized action.

## ADR-012: Preserve human edits and immutable audit history

**Status:** Accepted for v0.1.0

AI updates must not overwrite human edits. Overlapping semantic changes stop for human conflict resolution. Rejected candidates and prior review/decision records remain in audit history. Correct published content through a new change or revert commit, not history rewriting.

## ADR-013: Partial failure is explicit

**Status:** Accepted for general partial-failure handling; optional CMake DOT behavior superseded by ADR-027

Independent repositories may be processed separately, but inaccessible or failed scopes must be reported. PARTIAL/BLOCKED runs cannot be treated as complete System knowledge or published. Optional CMake DOT failure alone does not block unrelated work.

## ADR-014: Bounded and resumable repository ingestion

**Status:** Partially superseded by ADR-027 for Process-specific task planning; Task Record frequency superseded by ADR-025; Checkpoint/resume details superseded by ADR-023

Ingest validates source identity, plans bounded Analysis Tasks by engineering concern, reads only task-relevant source ranges, and persists a Task Report for every completed or partial task. A compact Checkpoint is used for multi-task/long-running work, interruption, or resume rather than as mandatory bookkeeping for every short run. Tasks are not split mechanically by file. Resume verifies pinned source revisions and the Wiki candidate/base before reusing results. Process Integration consumes durable reports first and performs targeted source re-reads only when needed. Host-native isolated Subagents may execute independent Ingest tasks; sequential execution remains the portable default. ADR-022 further assigns initial repository discovery to Init and defines Snapshot reuse. This workflow does not introduce a custom runtime, token service, database, or AST dependency.


## ADR-015: Sequential Session Handoff for bounded Ingest

**Status:** Superseded by ADR-023

Large Ingest runs may outlive a single model context. The workflow therefore supports sequential Sessions backed by fresh model contexts, with durable Task Reports, a versioned Checkpoint, a Handoff Note, and a minimal Context Pack. The Skill does not assume it can create a new IDE/chat conversation; when the host lacks that capability, it writes the handoff artifacts, prints a resume instruction, and stops for the user to open a fresh conversation. Session Handoff is not Subagent delegation and is not a fallback for the mandatory independent Review gate. Automatic context compaction may still occur; correctness must rely on persisted artifacts rather than chat history.

## ADR-016: Portable Wiki maintenance and query capture

**Status:** Accepted; Process/System page types are optional under ADR-027

Adapt the configurable LLM Wiki pattern with a destination-root AGENTS.md, a synchronized content index, contextual page links, an append-only operation log, and explicit query-to-Update capture. Keep Process/System entities and source-evidence gates. Source repositories at pinned commits serve as raw sources. Query remains read-only by default; opt-in logging permits log-only writes, and requested answer retention creates a reviewed candidate even when source commits are unchanged. Preserve existing human instructions and history. Operational events never establish knowledge validity and must not mutate frozen review/approval snapshots. See docs/wiki-maintenance.md.

## ADR-017: Repository-scoped Module and Code Knowledge Layer

**Status:** Historical; standalone workflow and snapshot portions superseded by ADR-028; optional code-knowledge concepts retained by ADR-027

This decision introduced repository-scoped implementation knowledge beneath the then-current Process model. Its source-inspection and evidence principles remain useful, but the dedicated Skill, model/provider contracts, and snapshot handoff are no longer part of the current workflow. The current rules are in ADR-027 and ADR-028.


## ADR-018: Adopt first-party Tree-sitter syntax extraction (initially optional)

**Status:** Superseded by ADR-024; retained as implementation history

Keep the Code Analysis Skill as the orchestrator and semantic authority, and add an optional first-party Tree-sitter helper for C/C++ syntax extraction. Use pinned Python bindings and prebuilt C/C++ grammar wheels with binary-only installation; do not compile the target project, introduce Clang AST, add MCP, or create a parser service. Persist normalized Component, Relation, Evidence, diagnostics, parser/grammar/extractor versions, checksums, scope, and source commit in the candidate Change Set; do not persist raw CST by default. Syntactic call sites remain unresolved until the Skill verifies their targets from source context. At the time of this initial decision, if compatible wheels were unavailable, the workflow fell back to bounded Skill source inspection. ADR-019 supersedes that fallback policy and makes the parser mandatory for C/C++ scope. This superseded ADR-004 only for introducing Tree-sitter syntax extraction.

## ADR-019: Require Tree-sitter preflight for C/C++ Code Analysis

**Status:** Superseded by ADR-020 and ADR-024

**Context:** The initial ADR-018 allowed C/C++ Code Analysis to continue with Skill-only source inspection when Tree-sitter wheels were unavailable. This made the structural inventory dependent on host setup and allowed two nominally identical Code Analysis runs to produce materially different levels of code structure without a clear gate.

**Decision:** Whenever the declared Code Analysis scope contains C/C++ source, the pinned Tree-sitter Runtime, C Grammar, and C++ Grammar are mandatory preconditions. The helper must verify exact package versions and initialize both grammars before file discovery. Missing, incompatible, or uninitializable dependencies block the affected Repository's Code Analysis and produce a user-visible installation instruction. The workflow must not silently install dependencies or fall back to Skill-only source inspection. Scopes containing no C/C++ source may continue with Skill source inspection. Installation remains user-authorized and uses prebuilt wheels only.

**Consequences:** This decision established a consistent parser baseline but introduced setup friction for source-only tasks. ADR-020 supersedes its mandatory-preflight and no-fallback policy; the extraction format, source pinning, and provenance requirements remain in force when the parser is used.

## ADR-020: Keep Tree-sitter optional and source-first

**Status:** Superseded by ADR-024; retained as implementation history

**Context:** Making Tree-sitter mandatory for every C/C++ Code Analysis run blocks simple, focused source investigations when the optional parser is absent or incompatible. Tree-sitter supplies syntax observations, not compiler-backed C++ semantics; its setup cost is not justified for every Process or function-level task.

**Decision:**
- Bounded Skill source inspection is the default analysis method for every language, including C/C++.
- Tree-sitter is an optional first-party syntax-index helper. Select it only when a specific bounded task materially benefits from bulk symbol, include-directive, or syntactic call-site discovery.
- Do not invoke or install Tree-sitter solely because C/C++ files are in scope. Installation remains explicitly user-authorized and uses the pinned prebuilt offline wheelhouse.
- If the parser is not selected, continue source inspection with `analysis_method: skill_source_inspection`. If a selected parser attempt is unavailable or fails, record `NOT_RUN` / `FAILED`, omit nonexistent artifacts, and continue source inspection. Only parser-dependent acceptance criteria become partial.
- If extraction succeeds, persist the normalized artifacts, checksums, exact source commit, parser/runtime/grammar/extractor versions, scope, counts, and diagnostics. Parser-derived facts remain candidate evidence and must be checked against source.
- A source commit mismatch or dirty tracked worktree still blocks analysis because the source evidence cannot be bound to the declared revision.
- Do not infer overload resolution, runtime reachability, control flow, data flow, or execution order from syntax-only parser output.

**Consequences:** Ordinary Ingest and C/C++ Code Analysis no longer require parser installation. The existing Tree-sitter extractor, wheelhouse, normalized JSONL format, and integrity tests remain available for tasks that benefit from syntax indexing. No Clang AST, target-project build, MCP service, or external analyzer is introduced by this decision.


## ADR-021: Use a minimal core Schema with question-driven extraction

**Status:** Partially superseded by ADR-027 for Process-specific coverage and ADR-028 for retirement of the Code Analysis Snapshot; its Repository-first Core assumption was later superseded by ADR-032 and ADR-034.

**Context:** The previous Schema catalogued many valid knowledge and workflow entities and supplied detailed templates. Although templates said to omit unsupported sections, the overall model could still be interpreted as a checklist that Init / Ingest should populate comprehensively. This encourages premature extraction, unnecessary fields, empty sections, and one-off schema growth before the actual engineering question is known.

**Decision:**
- Define a small stable core knowledge layer: System, Repository, Process, Claim, and Evidence.
- Treat Module, Code Component, Code Relation, Diagram Artifact, Interface, Workflow, Platform Profile, and Architecture Decision as optional question-driven extensions.
- Keep Source Manifest, Page-Source Map, Code Analysis Snapshot, Change Set, Review Report, Human Decision, and optional Task Records as separate provenance and workflow artifacts. Their correctness constraints remain strict where they protect source identity, Process coverage, traceability, approval, or publication.
- Derive a Task-Specific Extraction Contract from the actual engineering question when multiple attributes or structured relationships are needed. The contract is local to the task and does not automatically change the global Schema.
- Allow Query to perform bounded read-only source inspection when accepted Wiki knowledge is insufficient and the pinned source is available. Query never writes Wiki knowledge; requested persistence routes through Update.
- Promote a task-local field or entity to a reusable Schema Extension only through an explicit reviewed change after its semantics, reuse, evidence rules, versioning, compatibility, and Lint implications are established.
- Preserve Source Manifest schema v2 and LINT-015 Process delivery completeness. LINT-015 measures whether every in-scope Process has a valid page / approved omission / tracked deferral; it does not require every engineering topic or template section to be populated.

**Consequences:** Initial Wiki generation becomes smaller and more focused. The first Process baseline can be produced without a user prompt; later knowledge grows through real questions and verified updates. Claim/Evidence quality, source pinning, Process coverage, independent Review, human approval, and publication rules remain unchanged. See docs/wiki-schema.md, docs/question-driven-extraction.md, docs/claim-evidence-model.md, and references/analysis-task-template.md.

## ADR-022: Process-driven baseline Ingest with Init discovery reuse

**Status:** Superseded by ADR-027 for the Process-driven baseline; artifact simplifications are recorded by ADR-023, ADR-025, and ADR-026

**Context:** Ingest repeated repository path discovery, entry-point searches, and Repository Map construction already performed during Init. Its task, checkpoint, and session artifacts could also be interpreted as mandatory overhead for every small first-pass Process. At the same time, making Ingest depend on a user-supplied question would prevent it from producing the first useful Process Wiki when no question had yet been asked.

**Decision:**
- Init owns initial repository discovery and records a concise, revision-bound Repository Discovery Snapshot in the Initialization Report. The Snapshot contains candidate navigation paths and mappings; it is not behavioral evidence.
- Ingest validates and reuses the Snapshot. If it is missing or stale, Ingest performs targeted discovery only for the affected Repository/Process scope instead of repeating a full repository inventory.
- Ingest is Process-driven, not user-question-gated. Its first pass creates one bounded baseline task per in-scope Process by default, covering responsibility/boundary, implementing repositories, evident entry point, known Profile applicability, and material unknowns.
- The AI derives baseline questions itself. Additional startup, lifecycle, IPC, data-flow, concurrency, security, deployment, Module, Class, Function, and diagram analysis is added only when requested or materially needed.
- Every completed or partial task retains a durable Task Report with exact Claim/Evidence and limitations. A compact Checkpoint, Context Pack, and Session Handoff are used only for multi-task/long-running/resumable work or a genuine context handoff; a short one-pass baseline does not create them solely for bookkeeping.
- Ingest produces the candidate Process knowledge and returns it to the workflow orchestrator. The orchestrator generates the Process Coverage Report when a downstream stage requires it; Lint validates or refreshes the report before evaluating LINT-015. The orchestrator applies Lint, independent Review, Human Approval, and Publication according to the requested execution boundary.
- Claim/Evidence requirements, Manifest `wiki_coverage`, LINT-015, source pinning, and publication gates remain unchanged.

**Consequences:** Initial knowledge generation is cheaper and more predictable. Init discovery is reused rather than repeated, the first Ingest remains possible without a user prompt, and deeper code understanding grows only when a real Process concern justifies it. See `skills/wiki-init/SKILL.md`, `skills/wiki-ingest/SKILL.md`, `docs/context-management.md`, and `references/init-report-template.md`.

## ADR-023: Keep Ingest task state report-based; remove Session lifecycle

**Status:** Superseded by ADR-026

**Context:** Sequential Session Handoff added a second workflow layer around ordinary Ingest: Session IDs, Checkpoints, Context Packs, Handoff Notes, and resume sequencing. These artifacts duplicate progress already represented by Analysis Plans, Task Reports, and the Ingestion Report. They also imply host conversation lifecycle capabilities that a portable Skill cannot control.

**Decision:**
- Remove the Ingest Session model, Checkpoint template, Context Pack template, Session Handoff template, and the associated resume protocol.
- Keep one durable Task Report for each completed or partial Analysis Task. The Ingestion Report records task status, gaps, and the next action.
- If interrupted, save a partial Task Report and Ingestion Report. A later invocation revalidates the Source Manifest revisions and Wiki base, then continues only incomplete tasks from those reports.
- Do not create separate Session IDs, context handoff artifacts, or Checkpoint files for Ingest.
- Keep publication progress records and their transactional checkpoints. They protect idempotent Git publication and are unrelated to model-context lifecycle.
- Keep the mandatory isolated Subagent for independent Review. Removing Ingest Session Handoff does not permit manual or same-context Review.

**Consequences:** Ingest has fewer workflow artifacts and no artificial Session lifecycle. Task Reports remain the durable record of findings and continuation. Publication safety and independent Review isolation are unchanged.

## ADR-024: Defer parser and AST extraction; use bounded source inspection

**Status:** Partially superseded by ADR-028; parser/AST deferral remains in effect

**Context:** The optional Tree-sitter experiment introduced a parser runtime, C/C++ grammar wheels, installer, extractor, normalized parser artifacts, parser-aware Lint, CI, and tests. These facilities add maintenance and setup cost before the project has demonstrated that parser output materially improves Process Wiki quality. Tree-sitter supplies syntax observations, not compiler-backed C++ semantics.

**Decision:**
- Remove the first-party Tree-sitter extractor, offline wheelhouse, installer, dependency manifest, parser-specific artifact schema, parser-aware Lint rules, CI workflow, and parser tests from the current repository.
- Use bounded Skill source inspection as the only built-in Code Analysis method for every language, including C/C++.
- Preserve optional repository-scoped Module, Component, Relation, and Diagram knowledge when it materially helps answer a question; ground findings in inspected source and exact evidence locators.
- Do not require an external analyzer. If a derived analysis tool is explicitly used, treat its output as supplemental evidence and verify material findings against original source.
- Keep Clang AST, compiler-backed semantic extraction, and target-project compilation deferred.

**Consequences:** The current workflow has no parser installation, grammar, parser-artifact, or standalone code-analysis dependency. Source inspection is performed directly by Ingest and Query. The former dedicated snapshot/provider workflow is retired by ADR-028.
## ADR-025: Make the Analysis Plan the task registry and fold Process coverage into Lint

**Status:** Partially superseded by ADR-027 for Process coverage and LINT-015; Analysis Plan simplification remains historical context for ADR-026

**Context:** The default Ingest path produced an Analysis Plan, a separate task definition/report for each task, an Ingestion Report, and a Process Coverage Report. These artifacts repeated information already owned by the Source Manifest, Process pages, Claim/Evidence records, Page-Source Map, and Lint Report. Requiring a Task Report for every completed baseline task made ordinary Ingest more administrative than analytical.

**Decision:**
- The Source Manifest remains the sole authority for Process inventory and `wiki_coverage`; the Change Set remains the sole authority for `process_coverage_scope`.
- The Analysis Plan is the sole task registry. It lists only in-scope tasks and records one task status: `pending`, `in_progress`, `complete`, `partial`, or `blocked`. It does not duplicate the full Manifest inventory or Change Set scope.
- Completed task findings are persisted directly in canonical Process/Module pages and Claim/Evidence records. The Analysis Plan links those outputs; completed tasks do not require separate Task Reports.
- A Detailed Task Record is optional and reserved for partial/blocked/interrupted work or complex tasks whose extraction contract or supplemental findings are not represented in canonical outputs.
- The Ingestion Report is a concise run summary with gaps and next actions. It does not duplicate the full task registry, Process inventory, Claim/Evidence contents, Process coverage table, or gate results.
- LINT-015 computes coverage directly from the Manifest, Change Set scope, Analysis Plan, Process pages, omission decisions, Page-Source Map, and discovery record. Its per-Process inventory and selected-scope / manifest-wide results are embedded in the Lint Report; the standalone Process Coverage Report is removed.
- Preserve Manifest schema v2, reverse Process coverage validation, Claim/Evidence traceability, source revision binding, independent Review, human approval, and publication safeguards.

**Consequences:** A normal Ingest run has one task registry and one concise run summary. Canonical knowledge records carry completed findings; optional Task Records preserve only work that cannot be represented there. LINT-015 remains strict while producing one authoritative coverage report inside Lint.


## ADR-026: Consolidate Ingest run reporting into the Analysis Plan

**Status:** Accepted for the Analysis Plan as the run/task record; Process-specific details superseded by ADR-027

**Context:** ADR-025 made the Analysis Plan the sole task registry and made detailed Task Records optional, but retained a separate Ingestion Report for run summaries and continuation. The Plan already owns task status, output references, gaps, and next actions. Maintaining a second file for run outcome and a second copy of gaps/next actions adds a write and read step without introducing a distinct source of truth.

**Decision:**
- Make the Analysis Plan the sole Ingest task registry, run-level summary, and normal continuation record.
- Add execution timing, Source/discovery summary, generated page and Claim/Evidence counts, gaps, and proposed next action to the Analysis Plan. Keep run outcome in the Change Set as its single source of truth.
- Derive task counts from the task registry; do not store duplicate counts.
- Keep Detailed Task Records optional and limited to task-specific extraction contracts or partial/blocked/interrupted findings that cannot be preserved in canonical pages and the Analysis Plan.
- Remove the standalone Ingestion Report template, Change Set report references, and all Skill/documentation requirements to create or consume an Ingestion Report.
- Keep Init, Ingest, Update, Lint, Review, Human Decision, and Publication records separate where they have distinct lifecycle or authority. Cross-source synthesis is recorded within Ingest rather than as a separate operation.
- Preserve the Change Set as the authority for source revisions, Wiki base, and Process coverage scope; preserve the Source Manifest as the authority for Process inventory and delivery disposition.

**Consequences:** A normal Ingest run produces one Analysis Plan plus canonical knowledge outputs. Continuation requires reading the Plan and only those optional Task Records it references. Run-level reporting no longer duplicates task state, gaps, or next actions. Claim/Evidence, LINT-015, independent Review, human approval, and publication safeguards are unchanged.


## ADR-027: Adopt a repository-first Code Wiki model

**Status:** Partially superseded by ADR-032 and ADR-034: Repository-first is no longer the shared Core / product boundary; removal of mandatory Process coverage and Process-specific schema requirements remains current.

**Context:** The original design assumed a process-oriented embedded/system project, with a fixed platform set, Repository-to-Process mappings, Process coverage dispositions, and System synthesis as the primary knowledge model. That specialization adds mandatory discovery, schemas, tasks, and Lint gates that are unnecessary for an ordinary code repository and makes the Wiki less portable.

**Decision:**
- Make a source Repository at a pinned commit the default analysis boundary and default unit of Init/Ingest.
- Make Page, Claim, Evidence, and Page-Source Map the default knowledge records.
- Treat Module, Component, Process, System, Interface, Workflow, Platform Profile, Relation, and Diagram as optional extensions created only when the code/question justifies them.
- Remove mandatory Process discovery, Repository-to-Process and Process-to-Profile mappings, per-Process baseline tasks/pages, Process omission approvals, wiki_coverage, process_coverage_scope, and LINT-015.
- Replace the schema-version-2 Process inventory Manifest with schema-version-3 repository identity/revision inventory for new work. Existing schema-version-2 manifests remain historical input and may be read for provenance; do not force-migrate them unless a user requests it.
- Keep Claim/Evidence traceability, Page-Source Map, incremental invalidation, Lint, independent Review, human approval, and explicit publication.
- Superseded on 2026-11-28: remove the separate Integrate Skill. Cross-repository synthesis is a bounded task within Ingest; deeper source inspection remains built into Ingest and Query. A higher-level architecture page is created only when a cross-repository question or architecture need justifies it.

**Consequences:** A single ordinary repository can be initialized, understood, queried, and maintained without inventing a Process/System/platform taxonomy. Completeness is evaluated against the user's declared repository/task scope and acceptance criteria, not exhaustive entity enumeration. Existing Process-oriented Wiki content remains readable as optional historical/domain knowledge.


## ADR-028: Fold code investigation into Ingest and Query

**Status:** Accepted for Code Profile source investigation; the shared Source / Profile workflow boundary is governed by ADR-032 and ADR-034.

**Context:** A separate Code Analysis Skill, model, provider contract, snapshot, and report duplicated capabilities already required by ordinary repository understanding and engineering Q&A. It also introduced an unnecessary handoff between source investigation and Wiki generation.

**Decision:**
- Make bounded source inspection a built-in capability of Ingest and Query; do not expose a separate Code Analysis Skill or route.
- Ingest starts with repository purpose, major structure, entry points, and main execution/data paths, then follows relevant symbols, callers/callees, configuration, tests, state, resource, concurrency, or error paths only when useful.
- Query retrieves accepted Wiki knowledge first and inspects the pinned source directly when the Wiki is insufficient or the question requires implementation-level verification. Query remains read-only by default.
- Update revalidates affected Claims and optional knowledge pages directly against the new pinned source revision; no separate analysis snapshot or handoff is required.
- Keep Module, Component, Relation, and Diagram as optional Wiki concepts. Record material facts through ordinary Claims, Evidence, and Page-Source Map entries.
- Remove the standalone Code Analysis Skill, model/provider contracts, and dedicated snapshot/report templates. Do not require AST, parser, compiler, or external analyzer infrastructure.
- If an external analysis tool is explicitly used, record its name/version and artifact locator as optional derived-tool provenance in the Evidence record; original source remains authoritative.

**Consequences:** Code investigation remains part of the Code Profile's Ingest, Query, and Update work. This does not make Repository the shared Core boundary; the Core remains source-neutral under ADR-032 and ADR-034.


## ADR-029: Same-context AI Review with explicit human approval

**Status:** Accepted

**Context:** The earlier Review contract required a fresh isolated Subagent invocation. The current implementation is Skill/Prompt-first and does not assume that an IDE host can create another conversation or prove context isolation. The mandatory Subagent requirement therefore contradicted the current entry Skill and Review Skill, while the same-context AI Review mode had already become the documented default.

**Decision:**
- After a required Lint PASS, the current Coding Agent performs a deliberate AI Review phase in the same conversation/context used for generation.
- Do not require or automatically delegate a Subagent, second conversation, separate model invocation, external orchestration service, or context-isolation capability.
- The AI Review must re-open the exact candidate, pinned source evidence, relevant accepted pages, and prior findings. It must challenge generation conclusions rather than repeat the generation summary.
- Every AI Review report records `review_mode: same_context_self_review`, `same_context_as_generation: true`, and `independent_verification: false`. It must disclose that it is a self-review and must not claim independent verification.
- If AI Review is requested but not performed or its report fails scope/snapshot validation, record execution as `NOT_RUN` or `INVALID`, leave the decision null, keep the Change Set at `pending_llm_review`, and block progression.
- Human Review/Approval remains a separate mandatory decision on the exact bound Change Set. AI Review PASS never approves or authorizes publication.
- Snapshot Binding remains mandatory for exact candidate/source identity across Lint, AI Review, Human Approval, and Publication. Snapshot integrity does not imply reviewer independence.
- Retain earlier ADR text as decision history. This ADR is authoritative for the current Review execution mode.

**Consequences:** The default workflow is portable across IDE hosts and does not depend on multi-agent orchestration. It preserves deliberate semantic challenge, evidence reopening, immutable snapshot binding, and human governance while accurately disclosing the limits of same-context review.

## ADR-030: General-purpose repository-first product scope

**Status:** Superseded by ADR-032 and ADR-034 for shared Core and product scope; its Code Profile-specific repository analysis guidance remains within the Code Profile.

**Context:** The initial project was shaped around a particular embedded/automotive engineering environment. Its fixed operating-system set, Process/System architecture, platform profiles, multi-repository expectations, and build-system examples are not representative requirements for a reusable Code Wiki Skill. ADR-027 already established Repository-first knowledge; this ADR makes the general-purpose product and validation scope explicit.

**Decision:**
- Design the current workflow for arbitrary software repositories, regardless of programming language, framework, build system, operating system, runtime model, deployment topology, or industry.
- A single source repository at a pinned commit is the default and is sufficient for Init, Ingest, Query, Update, and a first end-to-end POC.
- Multiple repositories, Git submodules, generated artifacts, configuration variants, and cross-repository synthesis are conditional capabilities. Use them only when the selected repository and task actually require them; never make them prerequisites.
- Keep Repository, Page, Claim, Evidence, and Page-Source Map as the default knowledge model. Do not require Process, System, Platform Profile, or any other domain-specific taxonomy. Optional concepts may be introduced only when the code and question justify durable value.
- Do not require a fixed number of repositories, a complete architecture/System Wiki, exhaustive module inventories, or predefined domain-specific questions in POC acceptance criteria.
- Validate usefulness against the selected repository's real purpose and main code paths, evidence traceability, query usefulness, and the existing Lint / same-context AI Review / human approval / publication boundaries.
- Preserve prior specialized ADRs and Changelog entries as historical design records. They do not impose current requirements; ADR-027 through ADR-030 describe the historical Code Wiki direction, while ADR-032 through ADR-034 define the current shared Core / Source / Profile direction.

**Consequences:** A representative single-repository POC can validate the core workflow without manufacturing cross-repository architecture or platform metadata. Additional scope is introduced only when a concrete use case demonstrates its value.

## ADR-031: Make code-wiki-lint the single quality-check entry point

**Status:** Superseded by ADR-034 for user-facing Skill naming; the single deterministic + same-context AI Review gate remains current.

**Context:** The workflow exposed deterministic Lint and same-context AI Review as separate Skills and separate reports. Users had to understand and coordinate two internal quality phases even though both ran in the same Agent context, inspected the same frozen candidate, were read-only, and formed one mandatory quality gate. This duplicated invocation and reporting without providing reviewer independence.

**Decision:**
- Keep code-wiki-lint as the only user-facing quality-check Skill.
- Run deterministic structural/provenance checks first. Only after they PASS, automatically run the same-context AI Review phase in the same invocation.
- Preserve separate phase results and the AI Review decision/execution states, but consolidate all findings, metadata, scope, limitations, and recommendations into one Lint Report.
- Keep the AI Review checklist as an internal reference used by the Lint Skill. Remove the standalone code-wiki-review Skill, AI Review task-invocation template, and separate AI Review report template.
- A deterministic-only diagnostic run may be explicitly requested, but it is not an overall quality-gate PASS and cannot proceed to human approval or publication.
- Any material candidate/source change requires a new complete Lint invocation, including both phases.
- Human approval and explicit publication authorization remain separate mandatory actions. AI Review PASS never approves or publishes a candidate.

**Consequences:** Users invoke one Skill and receive one report. The two kinds of checking remain logically distinct and independently visible in that report, while the workflow no longer exposes a separate Review Skill or report artifact. ADR-029 remains authoritative for same-context AI Review behavior; this ADR supersedes its separate invocation/report packaging only.

## ADR-032: Adopt a source-neutral Core record model

**Status:** Accepted; ADR-033 supersedes only the legacy compatibility and migration provisions

**Context:** ADR-027 and ADR-030 made Repository the default analysis boundary for the then Code-only product. The project is now being generalized to support multiple kinds of engineering sources and Knowledge Profiles. Keeping `repository_id`, `commit`, and `path` as mandatory Core fields would make every future Adapter inherit Git semantics. Replacing them without a compatibility plan would also invalidate existing Wiki workspaces, Evidence, Page-Source Maps, and approval bindings.

**Decision:**

- Separate the shared knowledge model from source-specific access and interpretation:
  - **Wiki Core** owns Pages, Claims, Evidence, Source Manifest, Page-Source Map, Change Sets, quality gates, human decisions, and publication.
  - **Source Adapters** own logical Source identity, immutable Revision resolution, extraction, source-native Locators, and change detection.
  - **Knowledge Profiles** own domain questions, optional concepts, relationships, and extraction guidance.
- Use `source_id`, `revision_id`, and Adapter-defined `locator` as the shared provenance envelope. The Core does not impose a fixed source-kind list, file-format allowlist, parser, or locator enum.
- New Wiki workspaces use Source Manifest schema v4, Evidence schema v2, and Page-Source Map schema v2.
- Original legacy compatibility decision (superseded by ADR-033): preserve the repository-oriented Manifest v3, unversioned legacy Evidence shape, and Page-Source Map v1 as a supported mode. This is historical context only; it is not current supported behavior.
- Original migration decision (superseded by ADR-033): migrate a legacy workspace through a candidate Change Set while preserving Source IDs, Revision IDs, Claim IDs, Evidence IDs, accepted history, and human edits.
- The currently executable Adapter remains Git. Git full commit SHAs and repository-relative paths are Git Adapter semantics, not universal Core fields. Non-Git Adapters are not implied by this schema change.
- Existing Code Profile concepts such as Repository, Module, Component, and `scope_type: repository` remain valid domain concepts. They do not define the shared Core provenance schema.

**Consequences:** The source-neutral Core can support multiple source types without changing the current Git-only runtime boundary or prematurely selecting concrete source formats, parsers, or a large universal domain schema. Only Manifest v4 / Evidence v2 / Page-Source Map v2 are supported; V3 legacy workspaces are unsupported and no migration path is provided, as decided by ADR-033. This ADR supersedes the default Core data-model choice in ADR-030; ADR-030's Code Profile guidance remains valid within the Code Profile.


## ADR-033: Use one canonical Source Model before first Wiki rollout

**Status:** Accepted

**Context:** ADR-032 correctly separated the source-neutral Core from Source Adapters and Knowledge Profiles, but also introduced a V3 legacy read mode and an explicit V3-to-V4 migration path to protect hypothetical existing Wiki workspaces. The generalized `llm-wiki` workflow has not been adopted to create production Wiki workspaces. Maintaining an unused compatibility path adds branches to Init, Ingest, Query, Update, Lint, templates, and tests without protecting real user data.

**Decision:**

- Use one canonical storage generation: Source Manifest schema v4, Evidence schema v2, and Page-Source Map schema v2.
- Remove V3 legacy readers, legacy field aliases, dual-mode workflow branches, V3-to-V4 migration instructions, and compatibility-only tests.
- Treat missing, unsupported, or mismatched schema generations as INVALID. Skills stop and report the offending artifact; they do not guess, repair, convert, or fall back to another generation.
- Keep the current `schema_version` fields and values (4 / 2 / 2). They identify the canonical record formats; they do not imply support for earlier generations.
- Keep immutable Source Revision IDs and historical revision references while Evidence or accepted Wiki history depends on them. Source revision provenance is not legacy schema compatibility.
- Reconsider backward compatibility only when real adopted workspaces or external consumers exist, and make that a separate explicit decision with concrete fixtures and acceptance criteria.

**Consequences:** The executable Skills and storage contract have one path instead of a legacy/current split. No V3-to-V4 migration is provided. Before first adoption, old-format test data should be recreated under the canonical contract rather than supported through production compatibility code. This ADR supersedes only ADR-032's legacy compatibility and migration provisions; ADR-032's Core / Adapter / Profile separation and source-neutral provenance model remain authoritative.


## ADR-034: Make Source / Profile the shared workflow contract

**Status:** Accepted

**Context:** The repository has moved from a Code Wiki product to a source-neutral Engineering Wiki. The shared Core and storage records are already source-neutral, and the shared Ingest / Query / Update / Lint Skills select Knowledge Profiles by the user's objective. However, the remaining Init entry point, compatibility wrappers, operational documentation, templates, and acceptance tests still expose Code-first naming or historical assumptions. The project has not been rolled out with production Wiki workspaces, so retaining those aliases adds ambiguity without protecting adopted data.

**Decision:**
- Make Source and Knowledge Profile the two independent dimensions of the shared workflow. Source Adapters determine how a source is identified, versioned, read, and located; Profiles determine which engineering knowledge is understood and extracted.
- Use exactly five user-facing workflow Skills: `wiki-init`, `wiki-ingest`, `wiki-query`, `wiki-update`, and `wiki-lint`. Rename the Git-backed Init entry point to `wiki-init`; it initializes the currently supported Git Adapter and does not imply that non-Git Adapters exist.
- Remove the pre-generalization `code-wiki-*` compatibility entry points rather than maintaining duplicate names. New prompts, examples, and tests use only the shared `wiki-*` paths.
- Keep `code`, `spec-design`, and `architecture-synthesis` as Knowledge Profiles. Select them from the knowledge objective, not from the Source type, path, or file extension. Code-specific repository page conventions remain inside the Code Profile and must not become shared Core requirements.
- Allow one Git Source to contain implementation, requirements, design documents, tests, and configuration. Apply multiple Profiles to the same Source / Revision when the task needs those perspectives; keep their Claims and Evidence semantics distinct.
- Keep the current executable boundary explicit: Git is the only implemented Source Adapter. Independent non-Git document / media Sources remain unsupported until an Adapter is implemented and validated. This cleanup adds no Adapter, parser, file-format allowlist, service, or runtime.
- Align operational documentation, templates, fixtures, and manual acceptance matrices with this contract. Keep superseded ADRs and Changelog entries as historical records, but make their superseded status explicit.

**Consequences:** The repository exposes one consistent Source / Profile workflow without old Code Wiki aliases. A user can initialize a Git Source once, then use the shared Skills with Code, Spec / Design, or Architecture Synthesis as required. Documentation stored inside Git can participate when the host can read it and the Git Adapter can locate it; independent external documents remain outside the implemented runtime boundary.
