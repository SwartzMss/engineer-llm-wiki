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
- Repository and page scope:
- Run outcome: PASS / PARTIAL / BLOCKED / FAIL
- Overall quality gate: PASS / FAIL / PARTIAL / BLOCKED

## 2. Phase 1 — Deterministic Lint

- Execution: COMPLETED / NOT_RUN
- Result: PASS / FAIL / PARTIAL / NOT_RUN

| Check ID | Check | Result | Scope | Evidence / exact location | Finding |
|---|---|---|---|---|---|
| LINT-001 | Required files and schema | | | | |
| LINT-002 | Stable IDs and metadata | | | | |
| LINT-003 | Manifest and pinned commits | | | | |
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
- Repository/component boundaries:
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
- FAIL: Deterministic Lint found an unresolved required violation.
- PARTIAL: required checks or declared scope could not be fully inspected.
- BLOCKED: a required phase did not run, its result is invalid, or a required prerequisite prevents safe continuation.
- REVISE: AI Review found fixable issues; return the candidate to generation/update, then rerun the complete Lint Skill.
- REJECT: AI Review found fundamental reliability problems; terminate this Change Set.

A deterministic-only report or AI Review NOT_RUN / INVALID is never an overall PASS. Lint is read-only and does not approve or publish the candidate.
