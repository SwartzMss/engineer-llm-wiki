# Workflow and State Model

The Change Set record shape is defined in `references/change-set-template.md`. Use it as the common record for a proposed Wiki change; the state rules below define the allowed meanings and transitions.

## 1. State domains are separate

The workflow MUST NOT use one status field to represent both the truth of a claim and the approval state of a Wiki change.

| State domain | Applies to | Answers |
|---|---|---|
| Claim status | One atomic knowledge claim | How well is this statement supported by current evidence? |
| Evidence status | One source locator | Can this exact source reference be resolved and trusted at its pinned revision? |
| Page content status | One Wiki page | Is this page a candidate, accepted, stale, or superseded? |
| Change status | One proposed Wiki change set | Where is this candidate in the quality and approval workflow? |
| Review execution status | One AI Review phase within a Lint invocation | Was the phase completed and was its result bound to the candidate/source snapshot? |
| Review decision | One valid, completed AI Review phase result in the unified Lint Report | What is the AI Review decision? |
| Human decision | One human decision record | What did the authorized human decide? |
| Publication status | One accepted Wiki revision | Is this revision part of the accepted/published Wiki history? |
| Run outcome | One workflow execution | Did this execution pass, partially complete, become blocked, or fail? |

Never infer one state domain from another. A `verified` claim does not mean its page is approved. A `PASS` review does not mean a change is published.

## 2. Claim status

Canonical values:

- `verified`: current, resolvable evidence directly supports the exact claim and its declared scope.
- `inferred`: the statement is an explicit, bounded derivation from cited evidence; reasoning and assumptions are recorded.
- `unknown`: evidence is insufficient, unavailable, or ambiguous.
- `stale`: one or more material source revisions or locators changed and have not been revalidated.
- `contradicted`: current evidence conflicts with the claim and the conflict is unresolved.

Allowed transitions:

| From | To | Condition |
|---|---|---|
| unknown | inferred | A traceable derivation is recorded, but direct proof is unavailable |
| unknown | verified | Direct evidence is located and checked |
| inferred | verified | Direct evidence now supports the exact statement |
| verified / inferred | stale | A supporting source revision/locator changes or becomes inaccessible |
| verified / inferred | contradicted | New evidence conflicts with the statement |
| stale | verified / inferred / unknown / contradicted | Revalidation determines the new status |
| contradicted | verified / inferred / unknown | Conflict is resolved by inspecting authoritative evidence |

A status transition MUST preserve the previous value and its review history. Do not silently overwrite a previously reviewed claim.

## 3. Evidence status

Canonical values:

- `valid`: the Source ID, immutable Revision ID, and Adapter-defined locator were resolved at the exact source revision.
- `unverified`: recorded but not yet resolved against the pinned revision.
- `stale`: the referenced source revision or locator changed.
- `inaccessible`: the source cannot currently be accessed.
- `conflicting`: sources disagree or the locator supports incompatible interpretations.
- `redacted`: sensitive source content was intentionally not copied; locator and redaction reason remain.

Evidence status is independent from Claim status. A claim may be `unknown` while its available evidence references are all `valid`, because those sources do not answer the question.

## 4. Page content status

Canonical values:

- `candidate`: generated or edited content not yet published.
- `accepted`: content included in the accepted Wiki revision after required gates and human approval.
- `stale`: one or more material claims/evidence references require revalidation.
- `superseded`: replaced by a later accepted page/revision; retain history and links.

A page's content status is not the same as a Change Set status. The candidate's workflow state is recorded by its Change Set; publication changes page content status to accepted. Source changes can make accepted pages stale without deleting their historical acceptance record.

Page content transitions:

| From | To | Condition |
|---|---|---|
| candidate | accepted | The owning Change Set is approved and explicitly published |
| accepted | stale | Supporting source evidence changes or becomes unavailable |
| accepted | superseded | A replacement page/change is accepted and published |
| stale | accepted | A new candidate revalidates affected claims, passes all gates, and is published |
| stale | superseded | A corrected replacement is published |

A rejected candidate never changes an already accepted page. A proposed deletion keeps the current accepted page until the deletion Change Set is approved and published; the old page then becomes superseded or is retained as a historical page.

## 5. Change-set status

Canonical values:

| Status | Meaning | Allowed next states |
|---|---|---|
| `draft` | Candidate is being generated or revised | `lint_failed`, `pending_llm_review`, `rejected` |
| `lint_failed` | Deterministic checks found blocking errors | `draft`, `rejected` |
| `pending_llm_review` | Deterministic Lint passed; the unified Lint Skill is performing or awaiting its internal AI Review phase. If that phase cannot run, the Change Set stays here while the run outcome is BLOCKED. | `llm_changes_requested`, `pending_human_review`, `rejected` |
| `llm_changes_requested` | Reviewer returned REVISE | `draft`, `rejected` |
| `pending_human_review` | The unified Lint gate completed with deterministic PASS and AI Review PASS; awaiting a human | `human_changes_requested`, `approved`, `rejected` |
| `human_changes_requested` | Human requested changes | `draft`, `rejected` |
| `approved` | Human approved the exact candidate snapshot | `published`, `approval_stale` |
| `approval_stale` | Approved snapshot no longer matches its approval binding | `draft`, `pending_llm_review`, `rejected` |
| `published` | Approved candidate was explicitly incorporated into accepted Wiki history | `superseded` |
| `rejected` | Candidate was rejected; it is immutable audit history | terminal |
| `superseded` | A later accepted revision replaces this published revision | terminal |

### Transition guards:

| Transition | Required condition |
|---|---|
| draft → lint_failed | Lint reports an unresolved required failure |
| draft → pending_llm_review | Deterministic Lint phase in the wiki-lint invocation returns PASS and the internal AI Review phase begins |
| lint_failed → draft | Blocking Lint findings have been corrected |
| pending_llm_review → llm_changes_requested | Review execution status is COMPLETED; the report is valid and bound to the exact candidate/source snapshot; reviewer returns REVISE |
| pending_llm_review → pending_human_review | AI Review execution status is COMPLETED; its section in the unified Lint Report is valid and bound to the exact candidate/source snapshot; reviewer returns PASS with no BLOCKER/MAJOR findings |
| pending_llm_review → rejected | Review execution status is COMPLETED; the report is valid and bound to the exact candidate/source snapshot; reviewer returns REJECT |
| llm_changes_requested → draft | Findings are acknowledged and a revised candidate is prepared |
| pending_human_review → human_changes_requested | Human records request_changes |
| pending_human_review → approved | Human records approve for the exact snapshot |
| pending_human_review → rejected | Human records reject |
| human_changes_requested → draft | Requested changes are accepted for implementation |
| approved → published | Human explicitly authorizes publication; the exact approved candidate is published; its durable publication receipt is completed and verified against the target history |
| approved → approval_stale | A bound revision, diff, scope, or relevant source changes |
| approval_stale → draft | Impact is re-evaluated and a new candidate is prepared |
| published → superseded | Published replacements cover all remaining page versions owned by this Change Set; no current accepted or stale page still names it as owner |

Supersession is evaluated at page-version granularity before changing a batch's state. If C1 publishes pages A and B and C2 later replaces only A, A belongs to C2 while B still belongs to C1; C1 remains published. Do not transfer B's ownership or invalidate its receipt merely to retire C1. Only retire C1 after no current accepted or stale page version depends on its ownership. Historical queries resolve states and receipts at the requested Wiki snapshot.

### Review execution status and run outcome

Review execution status is separate from both Change Set status and the AI Review decision. Use exactly:

- `NOT_RUN`: AI Review was not performed or did not complete.
- `RUNNING`: the current Agent is performing the AI Review pass.
- `COMPLETED`: the current Agent completed the report and checked required scope and exact candidate/source snapshot binding.
- `INVALID`: a report was returned but failed validation (for example, wrong snapshot, unauthorized edits, or missing mandatory scope).

The AI Review decision remains a separate field within the unified Lint Report and has exactly `PASS`, `REVISE`, or `REJECT`. It MUST be null unless Review execution status is `COMPLETED` with a valid report. `NOT_RUN`, `RUNNING`, and `INVALID` are not review decisions.

Review execution transitions:

| From | To | Condition |
|---|---|---|
| `NOT_RUN` | `RUNNING` | The wiki-lint Skill starts its internal AI Review phase after deterministic Lint PASS. |
| `RUNNING` | `COMPLETED` | The current Agent completes the report and validates required scope and exact candidate/source snapshot binding. |
| `RUNNING` | `NOT_RUN` | The review pass is interrupted or no completed report is produced. |
| `RUNNING` | `INVALID` | A report is returned but fails scope, read-only, or snapshot validation. |
| `INVALID` | `RUNNING` | The current Agent restarts Review after correcting the candidate or report inputs. |

A materially changed candidate or source snapshot requires a new review attempt; reset the current execution status to `NOT_RUN` and clear the current decision while retaining prior reports in audit history.

Run outcome is execution-level and has exactly `PASS`, `PARTIAL`, `BLOCKED`, or `FAIL`, as defined in docs/failure-handling.md. `BLOCKED` means a required prerequisite or gate prevents safe continuation; it is never a Change Set status or an AI Review decision.

If deterministic Lint has not returned a full required-scope PASS, do not transition the Change Set to `pending_llm_review`: keep it `draft` (or `lint_failed` when blocking deterministic findings exist) and set the run outcome to `PARTIAL` or `BLOCKED` as appropriate. After deterministic PASS, the Change Set enters `pending_llm_review` while the same wiki-lint invocation performs AI Review. If that phase is not performed or its result is invalid, keep Change Status at `pending_llm_review`, set Review execution status to `NOT_RUN` or `INVALID`, set Review decision to null, and set Run outcome to `BLOCKED`. Do not advance to human review.

A required check that is NOT RUN or PARTIAL cannot satisfy the Lint PASS guard. AI Review must run as a deliberate phase after generation; same-context execution is expected and must be disclosed. Human approval is never inferred from an LLM decision.

A failed or unavailable check MUST NOT be represented as PASS. If a required check cannot run, the candidate remains at its current Change Set status and the run is `PARTIAL` or `BLOCKED`; it cannot advance to human approval.

## 6. Review decisions

AI Review uses exactly:

- `PASS`: no BLOCKER or MAJOR finding; material claims, evidence, scope, and completeness are acceptable.
- `REVISE`: one or more fixable findings remain.
- `REJECT`: fundamental reliability problems, fabricated evidence, or repeated critical errors make the candidate unsuitable.

Severity values are `BLOCKER`, `MAJOR`, `MINOR`, and `INFO`. Any BLOCKER or MAJOR finding prohibits PASS. A score never overrides a blocking finding.

Human decisions use exactly:

- `approve`
- `request_changes`
- `reject`

Only an authorized human can create a human decision. AI Review PASS is a recommendation, not an approval.

## 7. Gate order and invariants

1. Generate candidate pages and reports.
2. Invoke wiki-lint once for the candidate.
3. Run structural/provenance checks as Phase 1 of that invocation; resolve blocking findings before proceeding.
4. After deterministic PASS, the same invocation performs AI Review as Phase 2 and records it in the unified Lint Report.
5. Resolve REVISE findings and rerun the complete Lint Skill (both phases) against the new candidate.
6. Present the exact candidate snapshot and review materials to a human.
7. Record a human decision bound to the candidate snapshot.
8. Publish only after explicit human approval and authorization for the publication action.

Invariants:
- No candidate content is treated as accepted knowledge before publication.
- Every published change must carry a `publication_record_ref`. Accepted/published labels alone never make knowledge queryable: Query verifies the matching binding, completed receipt, and observed finalization commit against actual target history. Withhold a change whose receipt is missing, incomplete, or invalid; unrelated verified published knowledge remains queryable. Publication progress uses booleans/commit observations, not new canonical states; see docs/publication-recovery.md.
- Query defaults to accepted/published knowledge only.
- Query capture is a new draft Change Set using the same gates, including when source revisions are unchanged. Index visibility reflects page/change state; a log event never grants approval or publication. See docs/wiki-maintenance.md for read-only query logging and frozen-snapshot handling.
- Rejected candidates and prior reports are retained as immutable audit history.
- Every review/approval is bound to exact revisions and scope.
- Frozen candidate records are snapshots; live state progress and post-freeze reports use the external binding/execution record until archival. Publication metadata finalization follows docs/human-review.md and cannot change reviewed knowledge content.
- Any material change after approval invalidates that approval.
- No Skill may approve its own generated content or silently publish/merge it.
- A missing or invalid AI Review pass sets Review execution status to `NOT_RUN` or `INVALID`, Review decision to null, and Run outcome to `BLOCKED`; Change Status remains `pending_llm_review`. AI Review runs in the current Agent context.
- An explicitly scoped stop follows docs/skill-contracts.md rather than the capability-failure rule: candidate-only stays draft before Lint; a scoped Lint PASS with Review omitted stays pending_llm_review, execution NOT_RUN, decision null, and overall workflow PARTIAL with the requested stage completion described separately.

## 8. Approval binding and invalidation

Each approval record MUST bind:
- change_id;
- candidate Wiki commit (or exact patch/diff digest when no commit exists);
- base Wiki commit;
- changed page IDs and paths;
- Source Manifest version/digest;
- relevant Source IDs and immutable Revision IDs;
- Unified Lint Report ID/digest (including deterministic and AI Review results);
- human decision, reviewer, timestamp, and rationale.

Approval becomes stale if the approved Wiki diff/candidate commit, reviewed page scope, relevant source revision, relevant manifest mapping, unified Lint Report, or impact set changes. An unrelated Source update need not invalidate approval if the approved scope's source snapshot and dependencies are demonstrably unchanged. Record that impact assessment; when uncertain, invalidate conservatively.

## 9. Re-review scope

After a change request or stale approval:
- rerun the complete Lint Skill over the candidate structure, including deterministic checks and AI Review for changed claims/pages plus dependent pages and explicitly modeled relationships;
- include prior findings and their disposition;
- obtain a new human decision for the new exact snapshot.

Do not reuse a previous PASS as if it reviewed changed content.
