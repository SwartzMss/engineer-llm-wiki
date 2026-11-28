# Lint Report

## 1. Run metadata

- Lint Report ID:
- Run ID:
- Timestamp:
- Candidate Change ID:
- Snapshot binding reference / expected digest:
- Binding verification and reconstructed candidate result:
- Wiki base commit / candidate commit or exact diff digest:
- Source Manifest version/digest:
- Source / Profile / page scope:
- Profile IDs applied:
- Run outcome: PASS / PARTIAL / BLOCKED / FAIL
- Overall quality gate: PASS / FAIL / PARTIAL / BLOCKED

## 2. Phase 1 — Deterministic Lint

- Execution: COMPLETED / NOT_RUN
- Result: PASS / FAIL / PARTIAL / NOT_RUN

| Check ID | Check | Result | Scope | Evidence / exact location | Finding |
|---|---|---|---|---|---|
| LINT-001 | Required files and schema | | | | |
| LINT-002 | Stable IDs and metadata | | | | |
| LINT-003 | Manifest and immutable source revisions | | | | |
| LINT-004 | Claim-Evidence mapping | | | | |
| LINT-005 | Locator resolution | | | | |
| LINT-006 | Page-Source Map consistency | | | | |
| LINT-007 | Internal links and references | | | | |
| LINT-008 | Relationship endpoints, types, and scope | | | | |
| LINT-009 | Stale / conflicting claims | | | | |
| LINT-010 | Secret / sensitive-data scan | | | | |
| LINT-011 | Wiki-local entry paths, policy, and package provenance | | | | |
| LINT-012 | Index coverage, summaries, page/change visibility, cross-links | | | | |
| LINT-013 | Append-only log and snapshot isolation | | | | |
| LINT-014 | Query-capture scope and original evidence | | | | |

For every NOT RUN check, state why and whether it blocks progression. Record not-applicable checks with their exact scope rationale.

## 3. Phase 2 — AI Review

- Execution status: NOT_RUN / RUNNING / COMPLETED / INVALID
- Decision: PASS / REVISE / REJECT / null
- Review mode: same_context_self_review
- Same context as generation: true / false
- Independent verification: false
- Read-only: true / false
- Pages / Claims / relationships reviewed:
- Relevant source revisions reopened:
- Excluded or inaccessible scope:
- Explicit limitation: this phase shares the generation Agent context and is not independent verification.

### AI Review findings

| Finding ID | Severity | Page / Claim | Exact statement | Evidence inspected | Problem | Required correction | Remediation owner | Human decision required? |
|---|---|---|---|---|---|---|---|---|

Severity: BLOCKER / MAJOR / MINOR / INFO. Remediation owner: Generation Agent / Human / None.

### Human-escalation triage

- Generation remediation items:
- Human decisions required (only irreducible material decisions):
- Non-blocking Unknowns / limitations:
- Items deliberately not escalated and why:

A BLOCKER or MAJOR finding prohibits PASS until corrected. Its severity alone does not mean the user must resolve it. A required check that did not run remains blocking and cannot be waived.

### Coverage and limitations

- Factual correctness:
- Evidence traceability:
- Applicable scope and variants:
- Source / Profile boundaries:
- Interface and relationship correctness:
- Lifecycle / error-path completeness:
- Cross-page consistency:
- Unsupported / unknown claims:
- Reviewer limitations and uninspected scope:

## 4. Consolidated findings

| Finding ID | Phase | Severity | File / Claim / locator | Problem | Required correction | Status |
|---|---|---|---|---|---|---|

## 5. Overall recommendation

- PASS: Deterministic Lint is PASS and AI Review execution is COMPLETED with decision PASS; no BLOCKER / MAJOR findings remain.
- FAIL: Deterministic Lint found an unresolved required violation, or AI Review returned REVISE / REJECT. Use the recommendation below to distinguish remediation from termination.
- PARTIAL: the user explicitly requested deterministic-only diagnostics, or required checks / declared scope could not be fully inspected without a hard execution block.
- BLOCKED: a required phase was expected but did not run, its result is invalid, or a required prerequisite prevents safe continuation.

Recommended action: PASS / REVISE / REJECT / NOT READY. REVISE means fix the candidate and rerun the complete Lint Skill; REJECT terminates this Change Set. PARTIAL and BLOCKED are never ready for human approval.

A deterministic-only report or AI Review NOT_RUN / INVALID is never an overall PASS. Lint is read-only and does not approve or publish the candidate.
