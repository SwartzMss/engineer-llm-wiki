# Detailed Analysis Task Template (Optional)

Use this record only when a task needs a detailed extraction contract, or when partial/blocked/interrupted work contains findings or continuation details not already preserved in canonical Wiki outputs. Simple baseline tasks belong only in the Analysis Plan.

## Task metadata

- Task ID:
- Objective:
- Process IDs:
- Repository IDs and pinned commits:
- Platform Profile IDs:
- Dependencies / exclusions:
- Acceptance criteria:
- Status: pending / in_progress / complete / partial / blocked
- Analysis Plan reference:

## Optional task-specific extraction contract

Use only when the task needs multiple attributes, a structured comparison, or explicit relationship tracing.

| Field / relationship | Meaning and value type | Required for this task? | Evidence needed |
|---|---|---|---|
| <only task-relevant field> | <meaning / type / unit> | yes / no | <source / test / configuration evidence> |

This contract is local to this task. It does not add fields to the global Wiki Schema. Missing values remain Unknown / Partial with a stated evidence gap.

## Supplemental findings / continuation

Do not duplicate Claims, Evidence, or page content already persisted in canonical outputs. Reference their IDs instead.

- Verified findings not yet promoted to canonical pages:
- Claim IDs / Evidence IDs already created:
- Inspected paths / source ranges:
- Unknowns / contradictions:
- Remaining acceptance criteria:
- Exact next action:
- Tool/output limitations:

Task status is workflow metadata only. `complete` does not set Manifest `wiki_coverage.status: documented`; LINT-015 verifies Process delivery independently.
