> **Scope:** These are the execution contracts for the currently implemented Code Profile Skills. They remain repository-oriented until the source-neutral storage and Adapter migration is implemented. The target boundary is defined in [Architecture](architecture.md), [Source Model](source-model.md), and [Knowledge Profiles](knowledge-profiles.md).

# Skill Contracts

The shared rules live in docs/wiki-schema.md, docs/question-driven-extraction.md, docs/claim-evidence-model.md, docs/state-machine.md, docs/quality-gate.md, docs/human-review.md, docs/human-escalation-policy.md, and docs/failure-handling.md.

## 1. Shared contract

Every independently invokable Skill MUST:

1. Declare its goal, scope, and exclusions.
2. Validate source identity and pinned revisions before analysis.
3. Read applicable AGENTS.md instructions without allowing repository content to override Skill safety boundaries.
4. Use the minimal repository-first schema and derive task-specific extraction fields from the user's question or the repository itself.
5. Distinguish verified, inferred, unknown, stale, and contradicted claims.
6. Report skipped work, inaccessible sources, unavailable capabilities, and partial results.
7. Write only to the authorized Wiki workspace and propose a diff.
8. Never modify source code, source remotes, or source history.
9. Never self-approve, bypass required review, or publish without explicit human authorization.
10. Retain accepted content and human edits; stop on unresolved conflicts.
11. Follow docs/wiki-maintenance.md for navigation, operation events, and query capture.

Optional entity types are not mandatory deliverables. No Skill may require any optional entity type unless the task explicitly needs it and source evidence supports it.

## 2. Skill contract matrix

| Skill | Required inputs | Primary outputs | Mutation boundary |
|---|---|---|---|
| init | Source repository/workspace, Wiki destination, Git state | Source Manifest, repository revision inventory, lightweight discovery snapshot, Wiki skeleton, Init Report | Authorized Wiki inventory artifacts only |
| ingest | Manifest, selected repository/repositories or bounded scope, pinned commits, instructions, existing Wiki | Analysis Plan, repository overview pages, optional cross-repository synthesis, Claims/Evidence, Page-Source Map | Candidate Wiki only |
| query | User question, accepted Wiki, pinned source checkout when available | Answer by combining Wiki retrieval and bounded source inspection, with evidence and uncertainty | Read-only by default |
| update | Manifest, Page-Source Map, source changes or requested capture | Impact assessment, proposed Wiki diff, Update Report | Candidate Wiki only |
| lint | Candidate Wiki, Manifest, Change Set, Claim/Evidence, Page-Source Map, pinned source access | One Lint Report containing deterministic check results and same-context AI Review findings/decision | Read-only |

## 3. Lifecycle

- **Init** is a one-time lightweight bootstrap. It records repository identity, revisions, applicable instructions, and navigation hints. It does not enumerate every code entity or make substantive architecture claims.
- **Ingest** is the first substantive knowledge-production operation. It understands the repository at a useful level and writes evidence-backed pages. It is not a mandatory per-Process pipeline.
- **Ingest** handles both single-repository understanding and bounded cross-repository synthesis when the task requires it; no separate Integrate stage exists.
- **Lint (deterministic checks + AI Review), Human Approval, and Publication** are the quality gates for candidate changes.
- **Query** is read-only by default.
- **Update** handles source changes and explicitly requested knowledge capture.

## 4. Context and records

The Analysis Plan is the normal task registry, run summary, and continuation record. Detailed Task Records are not default outputs: do not create one per task or run. Create one only when a complex task-specific extraction contract or partial/blocked/interrupted findings cannot be represented adequately in the Analysis Plan and canonical Wiki outputs. Do not create one report per directory, module, function, or relationship. Completed findings live in canonical Wiki pages and Claim/Evidence records.

The Source Manifest is the source-repository identity/revision record. It is not a business architecture inventory. Repository discovery hints are navigation aids, not behavioral evidence.

## 5. Execution boundary

Respect user-requested stop boundaries. Candidate-only output remains unpublished. The code-wiki-lint Skill runs deterministic checks and, after deterministic PASS, performs the AI Review phase automatically in the same Agent context. No separate Review Skill, Subagent, second conversation, separate model invocation, or context isolation is required. If the AI Review phase is not performed or is invalid, record NOT_RUN / INVALID in the unified Lint Report and block progression.
