# Ingestion Report

## Run metadata

- Run ID:
- Started / completed:
- Outcome: PASS / PARTIAL / BLOCKED / FAIL
- System ID:
- Repository ID:
- Repository path:
- Pinned source commit:
- Process IDs:
- Platform Profile IDs:
- Wiki base commit:
- Candidate change ID:
- Resumed from Checkpoint: yes / no
- Analysis Plan path:
- Checkpoint path:

## Process inventory coverage

- Process Coverage Report path:
- Scope mode: full_manifest / selected_processes
- Selected Process IDs:
- Out-of-scope reason:
- Declared Process count:
- In-scope Process count:
- Documented:
- Intentionally omitted with valid decision:
- Deferred:
- Pending / missing disposition:
- Selected-scope result: PASS / FAIL / PARTIAL
- Manifest-wide result: PASS / FAIL / PARTIAL

The Process Coverage Report lists every Manifest Process exactly once. Task completion is not Process delivery completion.

## Inventory and scope

- Repositories inspected:
- Repositories skipped / inaccessible:
- AGENTS.md files read:
- Documentation inspected:
- Build configuration inspected:
- Entry points / service definitions identified:
- CMake DOT attempted: yes / no
- CMake DOT result and configuration:
- Explicit exclusions (generated, build, vendor, unrelated tests, etc.) and rationale:

## Analysis task coverage

| Task ID | Process | Profile | Objective | Execution status | Task coverage status | Task Report |
|---|---|---|---|---|---|---|

- Planned tasks:
- Completed tasks:
- Partial tasks:
- Blocked tasks:
- Not-started tasks:
- Context handoffs / Subagent tasks:
- Resume point / next action:

Task execution and coverage statuses are workflow metadata, not Claim or Change Set states.

## Process findings

| Process ID | Mapping status | Profiles | Task coverage | Wiki delivery disposition | Evidence | Notes |
|---|---|---|---|---|---|

## Generated artifacts

| Page / artifact | Path | Claims | Source refs | Status |
|---|---|---|---|---|

## Evidence and coverage

- Verified claims:
- Inferred claims:
- Unknown claims:
- Stale / contradicted claims:
- Unresolved interfaces / relationships:
- Lifecycle and failure-path coverage:
- Security / deployment coverage:
- Source ranges not inspected:
- Evidence locators requiring revalidation:

## Gaps and recovery

| Gap / failure | Affected task / scope | User-visible impact | Required action |
|---|---|---|---|

## Gate results

- Lint: PASS / FAIL / PARTIAL / NOT RUN
- Independent Review: PASS / REVISE / REJECT / NOT RUN
- Human decision: pending / approve / request_changes / reject

## Proposed next action

Do not describe the candidate as accepted or published unless the corresponding human approval and publication records exist. Do not describe a Process or Repository as complete when required Analysis Tasks remain partial, blocked, or not started.
