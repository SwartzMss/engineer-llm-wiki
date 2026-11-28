---
name: code-wiki-review
description: Review Code LLM Wiki claims against pinned source code and configuration, checking factual accuracy, Claim-Evidence fit, applicable scope, optional relationships, completeness, state consistency, and contradictions.
---

# code-wiki-review

## Goal

Act as a critical AI reviewer in the current Agent context after Lint PASS. This is a same-context self-review, not independent verification. Find unsupported, incorrect, incomplete, or overgeneralized claims; do not defend the generation output.

## Normative references

Follow docs/skill-contracts.md, docs/ai-review-execution.md, docs/wiki-schema.md, docs/question-driven-extraction.md, docs/claim-evidence-model.md, docs/state-machine.md, docs/quality-gate.md, docs/human-review.md, docs/failure-handling.md, and docs/language-policy.md. Use references/ai-review-task-template.md, references/review-report-template.md, and references/review-checklist.md.

Follow docs/wiki-maintenance.md when checking navigation, captured findings, and operation history. Return the review report to the current Agent workflow; follow the normal report persistence and log rules.

## Invocation and review mode

Run this Skill in the current Agent context after Lint PASS. Do not launch or require a Subagent, second conversation, or separate model invocation.

The reviewer is the same Agent that generated the candidate. Call this phase **AI Review** in reports and user-facing explanations. Explicitly disclose that it shares the generation context and does not provide independent verification.

Provide the reviewer with:
- exact candidate Wiki snapshot/diff and base commit;
- Source Manifest and relevant full source revisions;
- Claim-Evidence mapping and Page-Source Map;
- relevant source excerpts/locators;
- prior accepted pages and previous findings;
- this review procedure and checklist.

Do not treat the generator's conclusions as trusted facts. Use the candidate diff, Source Manifest, Claim-Evidence mapping, Page-Source Map, pinned source revisions, related accepted pages, and previous findings as the review scope. Re-open source evidence rather than trusting generation conclusions.

## Procedure

Review completeness against the declared repository/question scope, task-specific extraction contract when present, acceptance criteria, and evidence. Do not flag an absent optional entity page, field, or template section unless it is required by that scope or its omission leaves a material claim unsupported.

1. Declare review mode=same_context_self_review, read_only=true, and explicitly state that this is not independent verification.
2. Resolve and verify the immutable binding reference/digest under docs/snapshot-binding.md, reconstruct its exact candidate, then read the Source Manifest, Page-Source Map, changed Wiki pages, related accepted pages, and diff. Do not rely on the generator's prior verification or replace an upstream expected digest.
3. Enumerate material Claims and relationships in the changed scope.
4. Resolve each cited source against the exact pinned commit.
5. Verify that evidence supports the exact wording, relationship type, direction, and any explicitly declared variant or optional entity scope.
6. Challenge broad terms such as always, never, all configurations, required, and guaranteed.
7. Inspect relevant feature guards, compile options, runtime configuration, error paths, and variant-specific branches when applicable.
8. Check optional cross-repository or domain-specific mappings only when the candidate declares them and the task requires them.
9. Check that build dependencies, runtime dependencies, communication paths, and execution ordering are not conflated.
10. Check lifecycle, security, deployment, failure handling, and interface completeness only where applicable to the declared scope.
11. Check Claim status against Evidence status and source freshness.
12. Check Page-Source Map coverage and whether affected dependent pages are included.
13. Check that human edits, accepted content, and approval records have not been overwritten or reused for a different snapshot.
14. Compare related pages for contradictions, duplicate concepts, stale claims, and unsupported generalizations across configurations or variants.
15. Check index summaries and page/change visibility against this snapshot. For query capture, independently verify the new findings against original evidence and check duplication, inference, and scope; the generator's prior answer is not evidence. Check that maintenance entry instructions preserve the same trust and publication boundaries.
16. Return findings with exact Claim ID, page/locator, evidence, problem, severity, and required correction.

## Severity

- BLOCKER: fabricated evidence, major false architecture, unsupported security assertion, or false runtime/IPC relationship.
- MAJOR: material claim without adequate evidence, incorrect configuration/variant scope, major lifecycle/interface omission, broken provenance, or approval/state integrity failure.
- MINOR: weak locator, small inconsistency, or missing non-critical detail.
- INFO: optional improvement or follow-up investigation.

## Decision

- PASS: no BLOCKER or MAJOR findings; material claims are supported and correctly scoped.
- REVISE: fixable issues remain.
- REJECT: fundamental reliability problems exist.

A numeric score cannot override a BLOCKER or MAJOR finding. A required scope that could not be inspected prevents PASS and must be disclosed.

## Report format

Use references/review-report-template.md:
1. Review metadata and source revisions.
2. Review mode and same-context limitation.
3. Pages and Claims reviewed.
4. Findings table with severity and evidence.
5. Unsupported/unknown claims.
6. Cross-variant and cross-component consistency, when applicable.
7. State/approval integrity.
8. PASS / REVISE / REJECT recommendation.
9. Reviewer limitations.

## Authority boundary

Do not approve, merge, publish, or alter the candidate. Return the report to the orchestrator; it validates snapshot binding and persists the report. Human approval is a separate mandatory gate.
