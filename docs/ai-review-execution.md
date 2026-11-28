# AI Review Phase Within Lint

## 1. Policy

Engineering LLM Wiki has one shared user-facing quality-check entry point: skills/wiki-lint/SKILL.md.

That Skill runs two ordered internal phases:
1. Deterministic structural/provenance Lint.
2. AI Review after deterministic Lint PASS.

The current Coding Agent performs AI Review in the same conversation and context used for generation. No Subagent, second conversation, separate model invocation, external orchestration service, or context-isolation capability is required.

This is a self-review. It can detect factual errors, unsupported claims, weak evidence, omissions, and contradictions, but it does not provide independent-review guarantees. Reports and documentation MUST call it AI Review, not Independent Review.

AI Review is not a separately invoked Skill and does not produce a separate report. Its execution metadata, findings, and decision are recorded inside the unified Lint Report.

## 2. Roles

- **wiki-lint Skill / current Agent**: runs deterministic checks, then performs AI Review, consolidates both results into one report, and returns findings to the generation/update workflow.
- **Generation / Update workflow**: fixes REVISE findings in a new candidate and reruns the complete wiki-lint Skill.
- **Human reviewer**: examines the candidate diff and unified Lint Report, then makes the approval decision.

The same Agent may switch to a critical review stance and re-open cited source evidence, but MUST NOT claim that this creates a fresh context or independent verification.

## 3. Execution sequence

For a candidate-producing workflow (Ingest or Update), unless the user explicitly requests a narrower stage boundary:

1. Invoke skills/wiki-lint/SKILL.md once for the candidate.
2. Run the required deterministic Lint scope and verify the exact snapshot binding.
3. If deterministic Lint is FAIL, fix blocking findings in the generation/update workflow and rerun the complete Lint Skill. Do not run AI Review on a candidate that has not passed deterministic validation.
4. If deterministic Lint is PARTIAL or a required check is NOT RUN, disclose the limitation; do not claim overall PASS or proceed to human approval.
5. After deterministic Lint PASS, the same Skill invocation automatically performs AI Review in the current context.
6. Re-open the candidate Wiki and pinned source evidence. Do not rely only on the generation summary or previously written conclusions.
7. Record the AI Review execution status, decision, and findings in the same Lint Report as the deterministic checks.
8. If AI Review returns PASS, the unified quality gate is PASS and the candidate may proceed to Human Approval.
9. If AI Review returns REVISE, fix findings and rerun the complete Lint Skill against the new candidate.
10. If AI Review returns REJECT, terminate the current Change Set and preserve the unified report.

The Agent MUST NOT skip AI Review merely because it performed generation. The transition to the AI Review phase must be deliberate, use the internal checklist, and disclose the same-context limitation.

A user may explicitly request deterministic-only Lint for diagnostics. In that case AI Review is NOT_RUN, the result is not an overall quality-gate PASS, and the candidate cannot proceed to human approval or publication.

## 4. Review scope and evidence

Review the changed candidate and its relevant dependencies against the selected Profile IDs recorded in the Analysis Plan (Ingest) or Update Report (Update), checking that the Change Set's affected Source / page scope is consistent:

- Material Claims and their exact source Evidence.
- Source identity and immutable Revision IDs.
- Claim wording, scope, status, and evidence freshness.
- Page-Source Map coverage and affected dependent pages.
- Related accepted pages for contradictions, duplication, and stale statements.
- Candidate diff, human edits, approval records, and Change Set state.
- Required scope, omissions, unresolved questions, and checks not completed.

The Agent must re-open source locations at the pinned revisions wherever possible. Generation summaries, prior answers, comments, filenames, and directory names are not evidence by themselves.

## 5. Unified report requirements

The single Lint Report MUST record:

- Lint Report ID and Change ID.
- Snapshot binding reference and expected digest.
- Candidate Wiki commit or exact diff digest and base commit.
- Source Manifest version/digest and relevant Source IDs / immutable Revision IDs.
- Selected Profile IDs and the task / acceptance criteria reviewed, taken from the Analysis Plan (Ingest) or Update Report (Update).
- Deterministic Lint result and each required check result.
- AI Review execution status and decision.
- Review mode: same_context_self_review.
- Same context as generation: true; independent verification: false.
- Pages and Claims reviewed.
- Findings with severity, exact Claim ID, page/locator, source evidence, problem, and required correction.
- Generation remediation items, genuine human decisions required, and non-blocking Unknowns/limitations.
- Explicitly uninspected scope and checks not completed.
- Overall quality-gate recommendation.

Do not include hidden chain-of-thought. Provide concise findings and verifiable evidence only. Do not create a separate AI Review report.

## 6. Decisions and retry

- **PASS**: no BLOCKER or MAJOR findings; material claims are supported and correctly scoped. The unified Lint gate passes; proceed to Human Approval, not directly to publication.
- **REVISE**: fixable issues remain. Return the Change Set to draft, address findings, and rerun the complete Lint Skill on the new candidate.
- **REJECT**: fundamental reliability problems exist. Preserve the unified Lint Report; a materially new attempt receives a new Change ID.

Each materially changed candidate requires a new complete Lint run, including a new AI Review phase. Never reuse a PASS result for a changed candidate, changed source snapshot, or changed review scope.

## 7. Boundary

This workflow does not require host-native Subagent APIs, multiple model invocations, or context isolation. The host only needs to let the current Agent read the Lint Skill and internal checklist, inspect the candidate and pinned sources, and write the unified Lint Report.

Human approval and explicit publication remain separate mandatory gates. An AI Review PASS is not human approval.
