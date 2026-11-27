---
name: code-wiki-integrate
description: Synthesize repository knowledge when a question requires a higher-level view across repositories or components.
---

# code-wiki-integrate

## Goal

Build a higher-level architecture view only when useful; do not require a System or Process model.

## Normative references

docs/skill-contracts.md, docs/independent-review-execution.md, docs/wiki-schema.md, docs/question-driven-extraction.md, docs/claim-evidence-model.md, docs/state-machine.md, docs/failure-handling.md, and docs/language-policy.md. Use references/interface-template.md, references/workflow-template.md, and references/integration-report-template.md.

Follow docs/wiki-maintenance.md for navigation, cross-links, and operation logging.

Apply the execution boundary in docs/skill-contracts.md before later checks, including direct invocation and nested tasks. Candidate-only stops before Lint; no-Review never delegates a reviewer. Report skipped gates as NOT RUN due to user scope rather than missing capability. A full-workflow request retains automatic Review after Lint PASS.

## Preconditions

- Source Manifest pins the relevant repositories.
- The Analysis Plan is available when the current run created one. repository pages and Claim/Evidence records are the canonical knowledge inputs; optional Task Records are consulted only when they contain partial or supplemental findings. A missing Task Record is not a coverage gap.
- Relevant repository/component relationships have explicit evidence and status.
- The relevant repository knowledge exists and its candidate/accepted state is clear.
- The Manifest, relevant pages, Claims/Evidence, and Page-Source Map are available.
- Each input page has a content/review status and Claim-Evidence mapping.
- Required source revisions and relevant interface evidence are accessible.

If prerequisites are missing, produce an integration gap report rather than presenting a complete System architecture. Missing, partial, or blocked Analysis Tasks must remain visible; do not infer complete Process coverage from a Process page alone.

Candidate repository pages may be used to draft candidate System pages only if their unapproved status is preserved and every derived claim remains traceable. Published/reviewed Process pages are preferred inputs.

## Procedure

1. Read the Source Manifest, Change Set scope, Page-Source Map, relevant repository pages, and Analysis Plan. Read optional Task Records only when referenced for partial/supplemental work. Use the declared repository scope; do not invent an entity inventory.
2. Confirm relevant pages, Claims, Evidence, and referenced Task Records use the pinned repository revisions.
3. Verify only the repository/component relationships needed by the selected question.
4. Build the initial synthesis from repository pages, atomic Claims, Evidence records, and Analysis Plan status. Preserve candidate, partial, stale, and unknown states.
5. Do not reread entire repositories or repeat completed Ingest analysis. Reopen only the exact source ranges needed to validate evidence, resolve contradictions, inspect both sides of an interface, or answer a specific cross-process question.
6. If a missing relationship requires substantial new source analysis, add a focused follow-up Analysis Task to the Analysis Plan, execute it with the context-bounded Ingest rules, and update its status/output references.
7. For interfaces relevant to the selected integration question, compare providers and consumers and verify both sides where possible. Do not attempt an exhaustive interface inventory by default.
8. Classify each relationship precisely: build_depends_on, runtime_depends_on, communicates_with, provides_interface/consumes_interface, starts_before, or runs_on.
9. Create a relationship only when evidence supports its type, direction, endpoints, and profile scope. Otherwise record it as candidate/unknown.
10. Build System architecture and process maps with Claim-Evidence references.
11. Analyze startup, shutdown, suspend/resume, recovery, or data-flow workflows only when they are relevant to the selected scope or explain a material cross-Process dependency. Keep each profile separate where behavior differs; do not enumerate every lifecycle topic by default.
12. Compare platforms only where both sides of the comparison have been inspected.
13. Identify contradictions between Process pages, optional Task Records, source configuration, interface definitions, and System-level claims.
14. Update the System page and relevant evidence-backed relationships. Create or update Interface / Workflow pages only when their contract or sequence is important and reusable; otherwise record the findings on the System / Process pages. Update Page-Source Map dependencies, contextual links, and wiki/index.md, then persist the integration report and observed integrate event before freezing the candidate. Defer later gate events outside the frozen snapshot under docs/wiki-maintenance.md.
15. Reconcile the synthesis against the requested repository scope and ensure every material statement has supporting evidence.
16. Check the requested execution boundary first. Run Lint only if in scope; after PASS, verify the immutable binding under docs/snapshot-binding.md and automatically delegate skills/code-wiki-review/SKILL.md through references/review-agent-task-template.md only if Review is in scope. Wait for a completed, snapshot-bound report. When requested Review cannot be delegated/isolated, set execution NOT_RUN, decision null, Change Status pending_llm_review, and run outcome BLOCKED; never misclassify a user-selected stop this way. Keep results as a proposed diff until human approval and authorized publication.

## Outputs

- System overview and repository scope.
- Evidence-backed architecture and relationship map.
- Relevant Interface contracts with provider/consumer evidence, when warranted.
- Relevant profile-specific workflows, when in scope and supported.
- Cross-profile differences and explicit unknowns.
- Integration conflicts and open questions.
- Integration report and proposed diff.
- Synchronized navigation and an integrate event or explicit deferred-event location.
- Reports for gates actually requested and run. For a user-selected stop, list omitted gates as NOT RUN due to scope without fabricating reports. If requested Review delegation is blocked after Lint PASS, record execution NOT_RUN, decision null, Change Status pending_llm_review, and Run outcome BLOCKED.

## Failure behavior

Follow docs/failure-handling.md. Missing source pages, inaccessible repositories, one-sided interfaces, unresolved relationships, or contradictory evidence must appear in the report. Continue only independent scopes; return PARTIAL/BLOCKED when coverage is incomplete. Never infer a complete System architecture from partial inputs.

## Critical rule

A CMake target edge is a build dependency, not proof that one runtime process calls or communicates with another. Never convert it into a runtime relationship.
