# AI Review Execution

## 1. Policy

Code LLM Wiki uses one default Review mode:

**The current Coding Agent performs an explicit AI Review pass in the same conversation and context after Lint PASS.**

No Subagent, second conversation, separate model invocation, external orchestration service, or context-isolation capability is required. The Review Skill is invoked by the current Agent as a distinct workflow phase, not as an independent reviewer.

This is a self-review. It can detect factual errors, unsupported claims, weak evidence, omissions, and contradictions, but it does not provide independent-review guarantees. Reports and documentation MUST call it `AI Review`, not `Independent Review`.

## 2. Roles

- **Current Agent**: generates candidate knowledge, runs Lint, performs AI Review, fixes findings, and manages the Change Set.
- **Human reviewer**: examines the candidate diff and AI Review report, then makes the approval decision.

The same Agent may switch to a critical review stance and re-open the cited source evidence, but MUST NOT claim that this creates a fresh context or independent verification.

## 3. Execution sequence

After a candidate-producing workflow (Ingest or Update), unless the user explicitly requests a narrower stage boundary:

1. Run the required Lint scope.
2. If Lint is FAIL, fix blocking findings and rerun Lint. If Lint is PARTIAL or a required check is NOT RUN, disclose the limitation and do not claim PASS.
3. After Lint PASS, invoke `skills/code-wiki-review/SKILL.md` in the current context.
4. Re-open the candidate Wiki and pinned source evidence. Do not rely only on the generation summary or previously written conclusions.
5. Produce a structured AI Review report bound to the exact candidate and source revisions.
6. If the result is PASS, proceed to Human Approval.
7. If the result is REVISE, fix findings, rerun Lint, and perform AI Review again against the updated candidate.
8. If the result is REJECT, terminate the current Change Set and preserve the report.

The Agent MUST NOT skip Review merely because it performed generation. It must make a deliberate phase transition, use the review checklist, and record the limitations of same-context review.

## 4. Review scope and evidence

Review the changed candidate and its relevant dependencies:

- Material Claims and their exact source Evidence.
- Repository identity and pinned full commit SHAs.
- Claim wording, scope, status, and evidence freshness.
- Page-Source Map coverage and affected dependent pages.
- Related accepted pages for contradictions, duplication, and stale statements.
- Candidate diff, human edits, approval records, and Change Set state.
- Required scope, omissions, unresolved questions, and checks not completed.

The Agent must re-open source locations at the pinned revisions wherever possible. Generation summaries, prior answers, comments, filenames, and directory names are not evidence by themselves.

## 5. Report requirements

The report MUST record:

- Review ID and Change ID.
- Review mode: `same_context_self_review`.
- Candidate Wiki commit or exact diff digest.
- Source Manifest version/digest.
- Relevant source repository IDs and full commit SHAs.
- Pages and Claims reviewed.
- Findings with severity, exact Claim ID, page/locator, source evidence, problem, and required correction.
- PASS / REVISE / REJECT recommendation.
- Limitations, inaccessible evidence, and checks not completed.
- Explicit note: `This review used the same Agent context as generation and is not independent verification.`

Do not include hidden chain-of-thought. Provide concise findings and verifiable evidence only.

## 6. Decisions and retry

- **PASS**: no BLOCKER or MAJOR findings; material claims are supported and correctly scoped. Proceed to Human Approval, not directly to publication.
- **REVISE**: fixable issues remain. Return the Change Set to draft, address findings, rerun Lint, and repeat AI Review on the new candidate.
- **REJECT**: fundamental reliability problems exist. Preserve the report; a materially new attempt receives a new Change ID.

Each materially changed candidate requires a new AI Review pass. Never reuse a PASS report for a changed candidate, changed source snapshot, or changed review scope.

## 7. Boundary

This workflow does not require host-native Subagent APIs, multiple model invocations, or context isolation. The host only needs to let the current Agent read the Skill instructions, inspect the candidate and pinned sources, and write the review report.

Human approval and explicit publication remain separate mandatory gates. An AI Review PASS is not human approval.
