---
name: code-wiki-update
description: Update Code LLM Wiki after source changes or explicitly requested query writeback, preserving evidence, human edits, navigation, and approval validity.
---

# code-wiki-update

## Goal

Refresh affected knowledge or retain a requested query finding as a candidate change, keeping every accepted Claim tied to the exact revision that supports it.

## Normative references

docs/skill-contracts.md, docs/knowledge-profiles.md, docs/ai-review-execution.md, docs/wiki-schema.md, docs/question-driven-extraction.md, docs/claim-evidence-model.md, docs/state-machine.md, docs/human-review.md, docs/failure-handling.md, and docs/language-policy.md. Load `profiles/code.md` for the Code Profile knowledge maintained by this Skill. Use references/page-source-map-template.md and references/update-report-template.md.

Follow docs/wiki-maintenance.md for navigation, logging, and query capture. Use references/query-capture-template.md for requested answer writeback.

## Modes

- **Source update:** compare old/new source revisions and revalidate affected knowledge.
- **Query capture:** the user requests saving an answer or new finding. Source revisions may be unchanged; inspect the finding and create a reviewed knowledge diff. A normal question does not authorize capture.

Both modes use a candidate branch/worktree and the shared finish below. This Skill maintains Code Profile knowledge only; preserve the Profile scope of affected pages and Claims. If the requested update requires Spec / Design interpretation or cross-Profile synthesis, report that the corresponding execution route is not yet available rather than silently reclassifying the knowledge. If the Wiki has no prior initialized manifest/base, route to Init before attempting capture; do not invent a baseline.

Respect an explicit candidate-only or deterministic-only request under docs/skill-contracts.md. Candidate-only stops before Lint. Deterministic-only runs Phase 1 but marks the internal AI Review phase NOT_RUN; it is not a complete quality-gate PASS. Record later gates as not run; candidate delivery is not publication readiness. Snapshot binding, including uncommitted candidates, follows docs/human-review.md section 4.

## Preconditions

- Source Manifest and Page-Source Map exist and identify the selected Source IDs / revisions and affected pages.
- The Change Set identifies the affected Sources / pages and relevant source revisions.
- Current revisions of the selected Sources can be resolved by their Adapter. The currently executable Code workflow uses Git; inspect submodule pins only when Git submodules contribute to the selected scope.
- Accepted Wiki base and human-edited working state are available.
- No unresolved user changes will be overwritten.
- Require Manifest v4 and Page-Source Map v2, and validate every existing Evidence record as schema v2 before creating candidate changes. If a required artifact is missing or any existing record is malformed, unsupported, or mismatched, stop without writing and report INVALID; do not fall back or migrate.

If the previous mapping is missing or incomplete, report impact analysis as PARTIAL and broaden the review scope.

## Source-update procedure

1. Read the previous Source Manifest, Page-Source Map, accepted Wiki revision, and pending user edits.
2. Ask the responsible Adapter to resolve the current immutable revision for each selected Source. The current executable Code workflow uses the Git Adapter and resolves full commit SHAs; inspect submodule pins only when they contribute to scope.
3. Compare old/new immutable Revision IDs using the responsible Adapter. For Git, compare full commit SHAs; never rely on branch names alone.
4. Ask the Adapter for changed source-native locators. For Git, identify changed paths from Git history/diff where available.
5. Map changed locators to Evidence IDs, Claims, and every affected Wiki page using Page-Source Map dependency locators and Evidence locators.
6. Mark evidence, claims, affected code facts, Module pages, and diagrams sourced from changed locations stale until re-extracted or revalidated.
7. Re-read changed source and relevant surrounding context at the new immutable Revision ID. Follow affected callers, callees, tests, and configuration only as needed to revalidate existing claims; inspect both sides of changed interfaces when possible.
8. Revalidate affected component or cross-repository relationships when endpoints, contracts, configuration, or runtime behavior changed.
9. Compare candidate output with current Wiki and last accepted base. Preserve human changes.
10. If AI and human edits overlap semantically, stop and report a conflict; do not overwrite either side.
11. Update only affected Wiki pages and their relevant optional entities. Do not regenerate unrelated pages. If component boundaries materially change or the affected scope is uncertain, broaden review and preserve the prior mapping as history.
12. Update Source Manifest and Page-Source Map only for Source revisions and pages actually inspected. Add newly inspected revisions as selected and mark prior revisions historical unless they remain selected for an explicit comparison. Retain every historical revision still referenced by Evidence.
13. Assess whether prior approvals are invalidated. Any relevant source, diff, manifest mapping, or scope change makes the approval stale.
14. Continue through the shared finish.

## Query-capture procedure

1. Confirm the authorized finding/scope from the user's request; read the destination entry point, accepted index/pages, manifest/map, exact source revisions, and human edits.
2. Locate the best existing page to extend. Create a new page or optional entity only when its scope is distinct and durable reuse justifies it. Do not create a new global field or entity type for a one-off question. Report a no-op if the requested knowledge is already represented accurately.
3. Create a new draft Change Set with origin query_capture and a query-capture.md record using references/query-capture-template.md. Record the question as a bounded summary; do not persist the full chat.
4. Reuse existing Claim IDs and original Evidence where they support the same fact. Inspect evidence for new conclusions; create new atomic Claims with justified verified/inferred/unknown status. Derive task-local fields from the saved question only when needed; store one-off details in the existing page rather than promoting them into the global Schema. Neither a prior answer nor a Wiki summary substitutes for original source evidence. Use bounded Ingest for authorized missing source inspection.
5. Prepare candidate page/Claim/Evidence changes and update Page-Source Map dependencies. Preserve human edits and accepted knowledge. Record unchanged source revisions honestly; assess approval invalidation from the new knowledge diff even without a source diff.
6. If the finding exposes a potentially reusable field or entity, record a Schema Extension proposal separately. Promote it only when it recurs across independent tasks or Sources, or has a real machine-readable consumer, with stable semantics, evidence rules, versioning, compatibility, and Lint implications. Do not silently modify the global Schema during Query Capture.
7. Continue through the shared finish. Capture has no shortcut to accepted/published knowledge.

## Shared finish

1. Synchronize contextual page links and wiki/index.md in the candidate diff. Include actual content/change state and keep unpublished findings out of accepted navigation. Record changed administrative paths as well as knowledge pages.
2. Persist the update report and an observed update or capture event. Freeze the candidate snapshot; the unified Lint event (including both internal phases) and later publication events are returned to the orchestrator and persisted outside that frozen snapshot under docs/wiki-maintenance.md.
3. Recheck the execution boundary in docs/skill-contracts.md: candidate-only stops before Lint; deterministic-only runs only Phase 1 and marks AI Review NOT_RUN. Declare the affected Source / Profile / page scope in the Change Set. Invoke skills/code-wiki-lint/SKILL.md once; it validates references and evidence, then automatically performs AI Review after deterministic PASS. The unified Lint Report binds both phases to the same candidate/source snapshot. Do not delegate a Subagent or start another conversation. If the internal AI Review phase cannot execute or its result is invalid, record execution NOT_RUN / INVALID, decision null, Change Status pending_llm_review, and run outcome BLOCKED; a user-selected deterministic-only stop is reported separately as scoped completion and cannot proceed to human approval.
4. Present the source revision summary, impact/capture report, actual diff, findings, open questions, and the reached stop boundary. Proceed to human review only when it is in scope and the required gates passed. Retain existing approval/publication boundaries.

## Required outputs

- Old/new source revision summary.
- Changed Source / revision / locator inventory.
- Affected Evidence, Claims, pages, and dependent pages.
- Stale claims not yet revalidated.
- Human-edit conflict report, if any.
- Approval invalidation assessment.
- Lint Report with Source scope, source provenance, Evidence, links, and state results.
- One unified Lint Report for both phases. For a user-selected deterministic-only stop, mark AI Review NOT_RUN and state that the complete quality gate did not pass. If the internal AI Review phase is not performed or its result is invalid, record execution NOT_RUN or INVALID, decision null, Change Status pending_llm_review, and Run outcome BLOCKED.
- Proposed Git diff and update report.
- Update origin (source_update or query_capture), capture record when applicable, synchronized index/cross-links, and operation event persistence status.

## Failure behavior

Follow docs/failure-handling.md. If immutable source revisions cannot be established, do not update accepted Claims. If impact cannot be bounded, report PARTIAL and broaden review conservatively. If human edits conflict, pause the affected page for human resolution.

## Safety

Do not silently overwrite human-edited Wiki content. Preserve prior history. Do not mark a Claim verified merely because its Source revision changed; reopen the Evidence and validate it. Do not publish or merge without explicit human authorization.
