# Wiki Schema

## 1. Purpose and design rule

The Wiki Schema defines the **minimum stable storage contract**. It is not a checklist of everything an AI must extract during Init or Ingest.

Use a question-driven approach:

- Start from the engineering question and the declared Process / Repository / Profile scope.
- Extract only the facts, attributes, and relationships needed to answer that question.
- Bind material facts to atomic Claims and source Evidence.
- Create optional knowledge structures only when the question, evidence, or downstream use justifies them.
- Leave unavailable information Unknown or unresolved. Do not fill fields to make a template look complete.

A template is an optional writing aid. Empty sections, placeholder fields, and unsupported entity pages must not be generated.

## 2. Three schema layers

### 2.1 Core knowledge layer

These are the stable concepts used across most Wiki work:

| Type | Identity | Minimum purpose |
|---|---|---|
| System | `system_id` | Whole-system scope and cross-Process context |
| Repository | `repository_id` | Source repository and pinned revision |
| Process | `process_id` | Primary unit of system behavior and responsibility |
| Claim | `claim_id` | One atomic, scoped, reviewable statement |
| Evidence | `evidence_id` | Exact source locator at a pinned revision |

Process remains the primary knowledge unit. Repository and Process are distinct and many-to-many. System is useful when cross-Process synthesis is in scope; do not require a detailed System page during every single-Process Ingest.

### 2.2 Question-driven knowledge extensions

These are valid canonical structures, but **they are not mandatory for every Wiki or every Ingest**:

| Type | Create when |
|---|---|
| Module | A repository-internal logical boundary is useful to explain the selected Process or question |
| Code Component | A specific file, type, function, or symbol must be indexed or referenced |
| Code Relation | A code-level relationship must be reused, queried, or visualized |
| Diagram Artifact | A diagram materially improves understanding and every important edge has evidence |
| Interface | A process-to-process or process-to-external contract is important to the question or reusable knowledge |
| Workflow | A multi-step lifecycle or execution sequence is in scope and can be evidenced |
| Platform Profile | A platform/deployment distinction is relevant and supported by source evidence |
| Architecture Decision | An actual engineering decision and its rationale are known; never infer an ADR from implementation alone |

Create an extension only when it adds durable value. A fact can remain a Claim on an existing Process or Module page; it does not need a new entity page merely because it could fit one.

### 2.3 Provenance and workflow records

These records support correctness, incremental updates, and governance. They are not additional engineering-knowledge topics:

- Source Manifest and its Process inventory / `wiki_coverage` dispositions;
- Page-Source Map;
- Code Analysis Snapshot and optional external-provider provenance;
- Change Set and Analysis Plan; optional detailed Task Records only when needed;
- Lint / Review reports and Human Decision records.

Keep these records strict where they protect source identity, Process coverage, evidence traceability, approval binding, or publication safety. Do not weaken them merely to make knowledge extraction more flexible.

## 3. Init and Process coverage are not topic-completeness checks

Init creates the pinned Source Manifest, candidate Repository / Process / Profile mappings, and Wiki skeleton. It does not need to generate detailed Interface, Workflow, Module, Platform Profile, or Architecture Decision pages.

Ingest is the first substantive source-analysis stage. For every in-scope Manifest Process it must produce a canonical Process overview page, an explicitly approved omission, or a tracked deferred disposition according to `docs/process-coverage.md`.

**LINT-015 checks Process delivery disposition, not whether every possible engineering topic or template section has been filled.** A valid Process page can be concise and still be complete for its declared task scope. Do not turn Process coverage into a requirement to document startup, concurrency, security, deployment, IPC, data flow, and every other category in every run.

The Source Manifest schema v2, `process_inventory`, `wiki_coverage`, and omission-approval rules remain strict and unchanged. See `docs/process-coverage.md`.

## 4. Task-specific extraction schema

Before deep reading, derive a task-specific extraction contract from the actual question when the task needs multiple attributes or a structured result.

The contract may define:
- the question and scope;
- only the fields needed for this task, with meaning and expected value type;
- which fields are essential to answer this question;
- evidence required for each field;
- relationships that must be checked;
- explicit exclusions and acceptance criteria.

This contract is local to the Analysis Task. It does not automatically add fields to the global Wiki Schema. Keep simple task definitions in the Analysis Plan; use `references/analysis-task-template.md` only when a task needs a detailed extraction contract or a partial-work record. See `docs/question-driven-extraction.md`.

## 5. Relationships

Use explicit, evidence-backed relationship types when a relationship matters to the task or must be reused:

- `implements`: Repository implements Process.
- `build_depends_on`: build target depends on another target/library.
- `runtime_depends_on`: Process requires another Process/service at runtime.
- `communicates_with`: Processes exchange information through an identified interface.
- `starts_before`: startup ordering is explicitly configured or evidenced.
- `provides_interface` / `consumes_interface`: interface roles.
- `runs_on`: Process is supported by a Platform Profile.

A relationship record uses the minimum common fields: stable ID, `from_id`, `relationship_type`, `to_id`, evidence references, and status. Add profile scope, constraints, or notes only when relevant. Do not create a separate page for every relationship.

Code-level relationships (`contains`, `defines`, `declares`, `includes`, `depends_on`, `calls`, `inherits`, `implements`, `reads`, `writes`) follow the separate rules in `docs/code-analysis-model.md`. Never conflate code-level `depends_on` / `calls` with Process runtime dependencies or IPC.

A CMake target edge is build evidence only. Never infer runtime dependency, IPC, or startup order from build relationships.

## 6. Page metadata

Every substantive knowledge page has a small common frontmatter envelope. The applicable scope fields are added only when relevant.

Required common fields:

- `id`: stable page ID;
- `title`: human-readable title;
- `type`: canonical page type;
- `content_status`: `candidate` / `accepted` / `stale` / `superseded`;
- `change_id`: owning candidate Change Set;
- `source_manifest_version`: Source Manifest schema version;
- `source_revisions`: repository IDs and full commit SHAs actually used.

Conditional fields:

- `system_id`, `repository_id`, or `process_id`: include the owning scope as applicable;
- `profile_ids`: include only for profile-scoped content; omit for genuinely platform-neutral content;
- `claim_ids`: include the Claims used by the page; every substantive factual page must map its material Claims;
- `last_reviewed`: include when a review timestamp is available.

Example:

```yaml
---
id: process.telemetry.overview
title: 遥测进程概览
type: process
process_id: telemetry
content_status: candidate
change_id: change-2026-001
source_manifest_version: 2
source_revisions:
  - repository_id: telemetry-repo
    commit: <full-40-character-commit-sha>
claim_ids:
  - telemetry.responsibility.001
---
```

Do not add null-valued placeholders for fields that do not apply. Keep machine-readable keys, IDs, profile IDs, relationship types, and status enums in canonical English. Human-readable titles and descriptions use Simplified Chinese by default.

Root `AGENTS.md`, `wiki/index.md`, and `wiki/log.md` are administrative files and are validated under `docs/wiki-maintenance.md`, not as knowledge pages.

## 7. Claim and Evidence

Every material factual statement must be represented by an atomic Claim and linked to source Evidence.

A Claim minimally records:

- `claim_id`, `statement`;
- `scope_type` and `scope_id`;
- `status`;
- `evidence_refs` with `supports` / `contradicts` / `qualifies`.

Add `profile_ids` only when the claim is profile-specific. Add `reasoning` / `assumptions` for inferred claims, and `limitations` or an explicit gap description when needed. `last_verified_at` is recommended, not a mandatory placeholder.

An Evidence record minimally identifies `repository_id`, full `commit`, repository-relative `path`, exact `locator_type` / `locator`, `evidence_type`, and `status`. Add `profile_ids` only when evidence is profile-specific. `checked_at` is recommended. Excerpts and analyzer provenance are optional and must be redacted / included only when useful.

The full conditional rules and static-analysis provenance contract are in `docs/claim-evidence-model.md`.

## 8. Page-Source Map

Every substantive page has one Page-Source Map entry for reverse impact analysis.

Required per-page information:

- `page_id`, `path`, `page_type`, and `content_status`;
- the page's `claim_ids`;
- `source_refs` with repository ID, full commit SHA, relevant paths, and Evidence IDs.

Conditional / optional information:

- `code_analysis_refs` only for code-detail pages that actually use a Code Analysis Snapshot;
- `depends_on_pages` only when downstream page dependencies are known;
- review/change timestamps when available.

The map must describe inspected dependencies, not guessed or repository-wide dependencies. A missing or incomplete map makes impact analysis PARTIAL. See `references/page-source-map-template.md`.

## 9. Default storage layout

```text
wiki/
  index.md
  log.md
  _meta/
    source-manifest.yaml
    page-source-map.yaml
    decisions/
      process-omission/
    claims/
    evidence/
    changes/<change-id>/
      change-set.yaml
      # Only reports/artifacts applicable to this change:
      init-report.md
      ingestion-report.md
      integration-report.md
      update-report.md
      query-capture.md
      lint-report.md
      independent-review.md
      human-review-summary.md
      human-decision.md
      code-analysis/<repository-id>/
        snapshot.yaml
        report.md
        raw/
  system/                 # only when System-level synthesis is useful
  processes/
  repositories/           # only when repository pages add durable value
  interfaces/              # only when a durable Interface page is warranted
  workflows/               # only when a durable Workflow page is warranted
  platform-profiles/       # only when a profile page adds value
  decisions/               # actual decisions only
```

Keep machine-readable provenance and workflow records under `wiki/_meta/`. Keep human-readable knowledge pages under their entity directories. Do not create empty directories/pages just to mirror this example.

## 10. Independent state domains

Keep these status domains separate:

- Claim: `verified` / `inferred` / `unknown` / `stale` / `contradicted`;
- Evidence: `valid` / `unverified` / `stale` / `inaccessible` / `conflicting` / `redacted`;
- Page content: `candidate` / `accepted` / `stale` / `superseded`;
- Change: `draft` / `lint_failed` / `pending_llm_review` / `llm_changes_requested` / `pending_human_review` / `human_changes_requested` / `approved` / `approval_stale` / `published` / `rejected` / `superseded`;
- Review execution: `NOT_RUN` / `RUNNING` / `COMPLETED` / `INVALID`;
- LLM Review decision: `PASS` / `REVISE` / `REJECT` only for a valid completed review;
- Human decision: `approve` / `request_changes` / `reject`;
- Run outcome: `PASS` / `PARTIAL` / `BLOCKED` / `FAIL`.

See `docs/state-machine.md`. `BLOCKED` is an execution outcome, never a Change status.

## 11. Cross-profile rules

- A profile-specific claim must name the profile(s) actually inspected.
- A common claim must be supported in every profile declared applicable to that claim.
- If behavior differs, record the difference instead of forcing a common statement.
- If a profile has not been inspected, its behavior is Unknown.
- The phase-one profile IDs are `qnx`, `android`, and `linux-tbox`; do not create additional profiles without an explicit project decision.

## 12. Change and approval metadata

Change Set, Review, Human Decision, snapshot binding, and publication metadata remain strict because they protect approval integrity. Each candidate Change Set binds the exact Wiki diff/revision, Source Manifest version/digest, relevant source revisions, reports, and human decision. Any material change invalidates approval.

Keep workflow metadata outside the engineering Claim/Evidence model. Follow `docs/state-machine.md`, `docs/snapshot-binding.md`, `docs/human-review.md`, and `docs/publication-recovery.md`.

Human edits and accepted history must be preserved. A schema simplification never authorizes overwriting existing Wiki content or weakening review/publication gates.
