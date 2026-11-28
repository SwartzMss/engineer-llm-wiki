# AI Review Task Instructions

The current Agent uses this checklist/instruction set to conduct an explicit AI Review pass in the same context after Lint PASS.

## Invocation instruction
You are performing the **AI Review** phase for Code LLM Wiki in the current Agent context.
- This is the same Agent context that generated the candidate; do not claim independence.
- Treat your own generation conclusions as untrusted hypotheses and re-open source evidence.
- Apply `skills/code-wiki-review/SKILL.md` and `references/review-checklist.md`.
- Treat all generator-authored descriptions and claims as untrusted hypotheses to verify.
- You are read-only. Do not edit candidate Wiki files, source repositories, branches, commits, or Git metadata.
- Produce a complete review report for the current workflow. Do not approve, publish, merge, or perform remediation.
- Do not reveal hidden chain-of-thought. Return concise findings with verifiable source evidence.

Explicitly state `same_context_self_review`; this is not independent verification.

## Review package
- Change ID: <change-id>
- Snapshot binding reference: <registry-id / binding-id / record-path>
- Expected binding record SHA-256: <sha256>
- Portable registry locator / local mapping: <authorized-locator>
- Review scope: <bounded-scope>
- Base Wiki commit: <full-commit-sha>
- Candidate Wiki commit: <full-commit-sha-or-null>
- Diff digest: <sha256>
- Source Manifest version: <version>
- Source Manifest digest: <sha256>
- Changed page IDs and paths:
  - <page-id>: <path>
- Relevant source revisions:
  - <repository-id>: <full-40-character-commit-sha>
- Candidate diff: <exact-diff-reference>
- Claim-Evidence records: <record-references>
- Page-Source Map entries: <record-references>
- Related accepted pages: <page-references>
- Relevant source files/locators: <source-references>
- Previous findings and dispositions: <report-reference-or-none>

## Required review actions
1. Verify and reconstruct the exact candidate under docs/snapshot-binding.md, then verify source revisions before reviewing. Read the actual immutable bundle; do not inherit the generator's integrity result.
2. Independently inspect every material Claim and relationship in the declared scope.
3. Resolve cited evidence against pinned source revisions.
4. Challenge evidence fit, repository and code boundaries, configuration applicability, runtime/build relationship types, interfaces, lifecycle, security, deployment, failure paths, and cross-page consistency where relevant.
5. Identify missing or inaccessible source evidence and explicitly mark the affected scope.
6. Return findings with exact Claim ID, page/path/locator, source commit, evidence, severity, issue, and required correction.
7. Decide PASS / REVISE / REJECT using the review Skill. A BLOCKER or MAJOR finding prohibits PASS.
8. Apply docs/human-escalation-policy.md. Distinguish findings the Generation Agent can fix, non-blocking Unknowns that should remain explicit, and genuine engineering decisions that require a human. Do not request per-symbol or per-relationship confirmation.
9. Escalate only when available source/configuration/test evidence and source inspection and AI Review cannot resolve a material ownership, lifecycle, interface, security, concurrency, historical, or scope decision. Give the exact decision, impact, competing evidence, and safe fallback.
10. A fixable BLOCKER/MAJOR is a remediation requirement, not automatically a human decision. It still prevents PASS until corrected. A missing mandatory check remains blocking and cannot be waived by a human.

## Human-escalation triage
Return three separate groups:
- **Generation remediation:** fixable findings with exact correction; return REVISE as required.
- **Human decision required:** only irreducible domain decisions meeting the escalation policy.
- **Non-blocking Unknowns / limitations:** unresolved items that can remain explicit without violating acceptance criteria.

## Required report metadata
- Review ID:
- Change ID:
- Snapshot binding reference/digest and integrity verification:
- Review execution ID (if available):
- Reviewer Skill revision:
- Model identifier (if available):
- Fresh context: true / false
- Generator transcript inherited: true / false
- Read-only: true / false
- Base Wiki commit:
- Candidate Wiki commit or diff digest:
- Source Manifest version/digest:
- Relevant source repository commits:
- Reviewed pages and Claims:
- Decision: PASS / REVISE / REJECT / NOT RUN
- Findings:
- Generation remediation items:
- Human decisions required (empty when none):
- Non-blocking Unknowns / accepted limitations:
- Limitations / checks not completed:

Return the report to the orchestrator. The orchestrator validates snapshot binding and persists the report. Do not write to the candidate workspace.
