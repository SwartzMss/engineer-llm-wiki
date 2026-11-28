# AI Review Report

## Review metadata

- Review ID:
- Execution status (orchestrator-validated): NOT_RUN / RUNNING / COMPLETED / INVALID
- Run outcome (orchestrator-owned): PASS / PARTIAL / BLOCKED / FAIL
- Change Status (orchestrator-owned):
- Timestamp:
- Candidate change ID:
- Snapshot binding reference (registry ID / binding ID / record path):
- Expected binding record SHA-256:
- Binding verification result, reconstructed tree, and payload/scope checks:
- Candidate Wiki commit / diff digest:
- Base Wiki commit:
- Source Manifest version/digest:
- Relevant source revisions:
- Review execution ID (if available):
- Reviewer Skill revision:
- Reviewer model identifier (when available):
- Review mode: `same_context_self_review`
- Same context as generation: true
- Independent verification: false (same-context AI self-review):
- Read-only: true / false:
- Review decision: PASS / REVISE / REJECT / null

## Review mode and limitation

Record Review mode as `same_context_self_review`, confirm read-only inspection, and state explicitly that generation and review used the same Agent context. The report must bind to the exact candidate/source snapshot. If the review was not performed, execution status is NOT_RUN. If the report is incomplete or bound to the wrong snapshot, execution status is INVALID.

Follow docs/snapshot-binding.md before reusing any candidate. Repeat the resolved reference/digest in the report; do not replace an upstream digest with the digest of altered payloads. Missing, corrupted, or mismatched binding data prevents a valid PASS.

## Review scope

- Pages reviewed:
- Claims reviewed:
- Relationships/interfaces reviewed:
- Build/configuration variants reviewed:
- Excluded or inaccessible scope:

## Findings

| Finding ID | Severity | Page / Claim | Exact statement | Evidence inspected | Problem | Required correction | Remediation owner | Human decision required? |
|---|---|---|---|---|---|---|---|---|

Severity: BLOCKER / MAJOR / MINOR / INFO. Remediation owner: Generation Agent / Human / None.

## Human-escalation triage

- Generation remediation items (fixable by the Generation Agent):
- Human decisions required (only irreducible material decisions; state impact, evidence, and safe fallback):
- Non-blocking Unknowns / limitations (remain explicitly unresolved; no user confirmation required):
- Items deliberately not escalated and why:

A BLOCKER or MAJOR finding prohibits PASS until corrected. Its severity alone does not mean the user must resolve it; route fixable findings to Generation remediation. A required check that did not run remains blocking and cannot be waived.

## Coverage assessment

- Factual correctness:
- Evidence traceability:
- Applicable scope and variants:
- Repository/component boundaries:
- Interface and relationship correctness:
- Lifecycle / error-path completeness:
- Cross-page consistency:
- Unknowns and limitations:

## Unsupported / unknown claims

List each claim that cannot be verified, with the source inspection needed to resolve it. Separate material decisions requiring a human from non-blocking Unknowns that can remain explicit. Do not ask the user to confirm every unresolved call site or symbol.

## Review decision

Set a decision only when execution status is `COMPLETED` and the current Agent has checked required scope and exact snapshot binding:

- `PASS`: no BLOCKER or MAJOR findings.
- `REVISE`: fixable issues remain.
- `REJECT`: fundamental reliability problems exist.

For `NOT_RUN` or `INVALID`, leave the review decision null. If review is blocked after Lint PASS, keep Change Status at `pending_llm_review` and set Run outcome to `BLOCKED`. `BLOCKED` is a run outcome, not a review decision. The current Agent supplies its findings and recommendation and records the execution status and overall run outcome.

## Reviewer limitations

State unavailable repositories, source paths, tools, variant coverage, optional entity scope, or context limitations. This report is advisory and does not constitute human approval.
