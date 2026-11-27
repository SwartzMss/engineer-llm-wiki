# Lint Report

## Metadata

- Report ID:
- Timestamp:
- Candidate Change ID:
- Snapshot binding reference:
- Wiki base/candidate commit:
- Source Manifest version/digest:
- Repository scope:
- Overall result: PASS / FAIL / PARTIAL

## Check results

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

## Findings

| ID | Severity | File / locator | Problem | Required correction |
|---|---|---|---|---|

## Recommendation

- PASS: all required checks ran and passed.
- FAIL: a required deterministic check found an unresolved violation.
- PARTIAL: one or more checks could not execute or repository scope is incomplete.

A Lint PASS permits independent LLM Review only when Review is within the requested scope. Lint is not semantic approval.
