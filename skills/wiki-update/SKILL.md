---
name: wiki-update
description: Maintain an Engineering Wiki across source revisions or explicitly requested knowledge capture, preserving Profile scope, evidence provenance, human edits, and approval validity.
---

# wiki-update

## Goal

Refresh affected Wiki knowledge after Source changes or retain explicitly requested Query findings as candidate knowledge. Apply the smallest relevant Knowledge Profile set, preserve existing knowledge perspectives, and keep every material Claim tied to exact Evidence at an immutable Source Revision.

This is the shared Update workflow. It is Source / Profile-driven, not Code- or Repository-first.

## Normative references

Follow:

- `docs/skill-contracts.md`
- `docs/knowledge-profiles.md`
- `docs/source-model.md`
- `docs/ai-review-execution.md`
- `docs/wiki-schema.md`
- `docs/question-driven-extraction.md`
- `docs/claim-evidence-model.md`
- `docs/state-machine.md`
- `docs/human-review.md`
- `docs/failure-handling.md`
- `docs/language-policy.md`
- `docs/wiki-maintenance.md`
- `docs/snapshot-binding.md`
- `docs/publication-recovery.md`

Load only the Profile guidance needed for the affected knowledge and requested objective. Use `references/page-source-map-template.md`, `references/update-report-template.md`, and, for Query Capture, `references/query-capture-template.md`.

## Modes

- **Source update:** compare old and new immutable Source revisions, map changed source-native locators to dependent Evidence / Claims / Pages, and revalidate affected knowledge.
- **Query capture:** the user explicitly requests that a Query finding be saved, documented, or used to update the Wiki. Source revisions may be unchanged; create a reviewed knowledge diff rather than fabricating a source change.

Both modes use a candidate branch / worktree and the shared finish below. A normal Query does not authorize capture. If the Wiki has no initialized Manifest / accepted base, route to the supported Init workflow before writing; do not invent a baseline.

## Profile scope resolution

Profile selection is based on the knowledge objective and the existing knowledge being maintained, never merely on Source type, file extension, page path, or repository presence.

### Source update

1. Resolve affected Pages through the Page-Source Map and their linked Claims / Evidence.
2. For each affected Page, inspect its owning Change Set and originating Analysis Plan / Update Report where available to recover the Profile IDs actually applied to that knowledge.
3. Load the smallest Profile set needed to revalidate the affected knowledge. Affected Pages may have more than one relevant perspective; keep those Claims distinct.
4. Page paths, titles, page types, and directory names are navigation hints, not authoritative Profile attribution.
5. If historical Profile attribution is unavailable, do not invent a Profile ID or silently reclassify the existing Claims. Inspect the Page and original Evidence to identify the narrowest defensible interpretation lens. Disclose the missing attribution. If multiple interpretations materially change the result and cannot be resolved, leave the affected semantic Claims stale and report PARTIAL / BLOCKED pending clarification.
6. If the requested update adds a genuinely new knowledge perspective, select its Profile from the explicit objective and create separate Claims / evidence-backed content as needed. Do not overwrite or relabel existing Claims to make them appear to have always belonged to that Profile.
7. Treat `architecture-synthesis` as an additional lens only when a material relationship across Source boundaries or knowledge perspectives must be revalidated. Pair it with the relevant domain Profile(s); never activate it alone.

### Query capture

1. Select the smallest Profile set from the user's explicit save request and the finding's knowledge objective.
2. Resolve the existing Page / Claim / Evidence context and originating Profile guidance where available.
3. Preserve existing knowledge perspectives. A query comparing design intent with observed implementation may require `spec-design`, `code`, and `architecture-synthesis`; a single-perspective finding does not need all three.
4. Record the Profile IDs actually applied in the Update Report. Do not add Profile fields to Page, Claim, Evidence, Source Manifest, Page-Source Map, or Change Set schema solely for routing.

Verify each selected Profile document's frontmatter `profile_id` exactly matches the selected ID. If a required Profile has no executable route in the current environment, report the limitation and do not silently substitute another Profile.

## Preconditions

- Source Manifest v4 and Page-Source Map v2 exist and validate.
- Every existing Evidence record validates as schema v2; an empty Evidence collection is valid.
- Selected Source IDs and immutable revisions resolve through their responsible Adapter.
- The Change Set and Page-Source Map identify the relevant Source / Page scope.
- The accepted Wiki base, human-edited working state, and relevant history are available.
- No unresolved user changes will be overwritten.
- The destination and candidate write scope are explicitly authorized.

If a required artifact is missing or any record is malformed, unsupported, or mismatched, stop without writing and report INVALID. Do not infer aliases, auto-repair, migrate, or fall back to another schema generation.

If the Page-Source Map file is absent or structurally invalid, stop Update without mutation and report INVALID. Restore the exact valid map from history, or use a separately authorized Init/reconstruction workflow before retrying; an empty map does not establish coverage for existing pages. If the map is structurally valid but its dependency/page coverage is incomplete, report impact analysis as PARTIAL and broaden the review scope conservatively. Reconstruct coverage only from inspected pages and sources in the candidate. Unresolved required coverage prevents full Lint PASS and progression to human approval.

The current executable Source Adapter is Git. Use only Git-backed Sources whose exact revisions and source-native locators can be resolved. Do not claim external non-Git update support or complete extraction of unreadable / unsupported assets.

Respect an explicit candidate-only or deterministic-only request under `docs/skill-contracts.md`. Candidate-only stops before Lint. Deterministic-only runs Lint Phase 1 but marks the internal AI Review NOT_RUN; it is not a complete quality-gate PASS and cannot proceed to human approval. Snapshot binding, including uncommitted candidates, follows `docs/human-review.md` section 4.

## Source-update procedure

1. Read the previous Source Manifest, Page-Source Map, accepted Wiki revision, Change Sets, relevant Analysis Plans / Update Reports, and pending human edits.
2. Resolve the current immutable revision for each selected Source through its responsible Adapter. A mutable branch, tag, timestamp, path, or checkout name is not an immutable revision. For Git, resolve the full commit SHA and inspect submodule pins only when they contribute to the selected scope.
3. Compare old and new immutable Revision IDs through the Adapter. Use revision comparison / change detection when available. For Git, use commit history / diff to identify changed source-native locators.
4. If the Adapter cannot provide complete change detection, treat impact as unknown. Do not infer that no content changed; broaden revalidation to the smallest safe scope or report PARTIAL / BLOCKED.
5. Map changed locators through Evidence and Page-Source Map dependencies to affected Claims and every affected Page. Incomplete coverage is not evidence of no impact; an absent or malformed map has already blocked this workflow at the precondition boundary.
6. Mark affected Evidence stale and affected Claims / Pages stale until they are re-read and revalidated. Do not modify unrelated knowledge.
7. Resolve the Profile scope of each affected Page using the Profile scope procedure above. Keep design intent, observed implementation, test results, and other perspectives separate.
8. Re-read changed source units and the smallest surrounding context needed under the selected Profiles. Revalidate existing claims against the exact new revision; reopen original locators and create new Evidence where the supporting source unit changed.
9. Revalidate cross-Source / cross-Profile relationships only when changed endpoints, contracts, requirements, interfaces, configuration, or behavior affect them. Verify both sides where possible; otherwise retain an explicit gap or conflict.
10. Compare proposed changes with the current Wiki and accepted base. Preserve human edits. If AI and human edits overlap semantically, stop and report the conflict; do not overwrite either side.
11. Update only affected Pages and justified dependencies. Extend existing pages before creating new ones. Do not regenerate unrelated pages or force all Profiles into one entity taxonomy.
12. Update Source Manifest and Page-Source Map only for Sources / revisions / pages actually inspected. Add new revisions as selected and mark prior revisions historical unless they remain selected for an explicit comparison. Retain historical revisions still referenced by Evidence.
13. Record the Profile IDs actually applied in the Update Report. Include the Source / Profile / Page scope, changed locators, impact assessment, stale Claims, revalidated Claims, and unresolved gaps.
14. Assess approval invalidation. Any relevant Source, diff, Manifest mapping, candidate content, or scope change makes prior approval stale.
15. Continue through the shared finish.

## Query-capture procedure

1. Confirm the user's explicit authorization and bounded finding / scope. Read the destination entry point, accepted index / Pages, Manifest / Map, exact Source revisions, owning Change Sets / reports, and human edits.
2. Select and load the smallest Profile set needed for the requested finding. Do not assume the Profile solely from the source file type or the path of an existing page.
3. Locate the best existing Page to extend. Create a new Page only when its scope is distinct and durable reuse justifies it. Do not create a global field or entity type for a one-off question. Report a no-op if the requested knowledge is already represented accurately.
4. Create a new draft Change Set with origin `query_capture` and a `query-capture.md` record using `references/query-capture-template.md`. Record the question as a bounded summary; do not persist the full chat.
5. Reuse existing Claim IDs and original Evidence where they support the same fact. Inspect original source evidence for new conclusions; create new atomic Claims with justified verified / inferred / unknown status. A prior answer or Wiki summary is not primary evidence.
6. If required evidence is missing, perform bounded source inspection only when the request authorizes that scope. Otherwise record the gap and leave the Claim unknown. Do not turn a plausible answer into a verified Claim merely because the user wants to save it.
7. Derive task-local fields only when needed; store one-off details in existing Page prose or tables. If a potentially reusable field / entity emerges, record a separate Schema Extension proposal. Do not silently modify the global Schema.
8. Prepare candidate Page / Claim / Evidence changes and Page-Source Map dependencies. Preserve accepted knowledge, human edits, and existing history. Record unchanged Source revisions honestly; approval invalidation is assessed from the knowledge diff even without a Source diff.
9. Record the Profile IDs actually applied in the Update Report and query-capture record.
10. Continue through the shared finish. Capture has no shortcut to accepted / published knowledge.

## Shared finish

1. Synchronize contextual Page links and `wiki/index.md` in the candidate diff. Keep unpublished findings out of accepted navigation. Record changed administrative paths as well as knowledge Pages.
2. Persist the Update Report and an observed update / capture event. Freeze the candidate snapshot. Events and reports created after freezing are returned to the orchestrator or persisted outside the frozen snapshot under `docs/wiki-maintenance.md`.
3. Recheck the execution boundary. Declare the affected Source / Page scope in the Change Set and record the Profile IDs actually applied in the Update Report. Do not add Profile fields to the Change Set schema. Invoke `skills/wiki-lint/SKILL.md` once. It performs deterministic checks and, after deterministic PASS, same-context AI Review against the exact candidate and pinned Source evidence. Do not delegate a Subagent or start another conversation.
4. If AI Review cannot execute or its result is invalid, record execution NOT_RUN / INVALID, decision null, Change Status `pending_llm_review`, and run outcome BLOCKED. A user-selected deterministic-only stop is separately reported as scoped completion, not full quality-gate PASS, and cannot proceed to human approval.
5. Present the Source revision summary, impact / capture report, actual diff, Profile IDs applied, findings, open questions, and reached stop boundary. Proceed to human review only when it is in scope and all required gates passed. Retain existing approval and explicit publication boundaries.

## Required outputs

- Update origin: `source_update` or `query_capture`.
- Profile IDs actually applied and the knowledge objective for each Profile.
- Old / new Source revision summary and changed source-native locator inventory; for Query Capture, state explicitly when Source revisions are unchanged.
- Affected Evidence, Claims, Pages, dependent Pages, and impact assessment.
- Claims revalidated and Claims remaining stale / unknown / contradicted.
- Human-edit conflict assessment and approval invalidation assessment.
- Updated Profile-appropriate Pages, Claims / Evidence, Page-Source Map, index, and contextual links as applicable.
- Query-capture record when applicable.
- Update Report, candidate Change Set, exact proposed diff, and observed operation event / persistence status.
- One unified Lint Report with deterministic and AI Review phase results, or explicit NOT RUN status when a requested stop boundary applies.
- Explicitly reported inaccessible Sources, unsupported structures, uninspected scope, extraction warnings, conflicts, and remaining unknowns.

## Failure behavior

Follow `docs/failure-handling.md`. If immutable Source revisions cannot be established, do not update accepted Claims. If impact cannot be bounded, report PARTIAL / BLOCKED and broaden review conservatively. If Profile attribution is materially ambiguous, leave affected semantic Claims stale and ask for the smallest necessary clarification. If human edits conflict, pause the affected Page for human resolution.

## Safety

Do not silently overwrite human-edited Wiki content. Preserve prior history. Do not mark a Claim verified merely because its Source revision changed; reopen the Evidence and validate it. Do not self-approve, merge, push, or publish without explicit human authorization.
