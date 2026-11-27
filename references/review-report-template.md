# Independent LLM Review Report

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
- Reviewer Subagent invocation/run ID:
- Reviewer Skill revision:
- Reviewer model identifier (when available):
- Host-native delegation capability:
- Fresh context: true / false:
- Generator transcript inherited: true / false:
- Read-only: true / false:
- Review decision: PASS / REVISE / REJECT / null

## Independence declaration

Record whether the reviewer was launched by a host-native Subagent delegation in a fresh context, without inheriting the generator transcript, and with read-only access. If no valid isolated invocation completed, execution status is NOT_RUN. If a report was returned but any mandatory condition is false or cannot be verified, execution status is INVALID. Neither status permits a Review decision.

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

Set a decision only when execution status is `COMPLETED` and the orchestrator has validated isolation and exact snapshot binding:

- `PASS`: no BLOCKER or MAJOR findings.
- `REVISE`: fixable issues remain.
- `REJECT`: fundamental reliability problems exist.

For `NOT_RUN` or `INVALID`, leave the review decision null. If review is blocked after Lint PASS, keep Change Status at `pending_llm_review` and set Run outcome to `BLOCKED`. `BLOCKED` is a run outcome, not a review decision. The Subagent supplies its findings and recommendation; the orchestrator owns the validated execution status and overall run outcome.

## Reviewer limitations

State unavailable repositories, source paths, tools, variant coverage, optional entity scope, or context limitations. This report is advisory and does not constitute human approval.
