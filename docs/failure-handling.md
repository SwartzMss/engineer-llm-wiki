# Failure Handling and Recovery

## 1. General rule

A failure must be visible, scoped, and recoverable. Never silently skip a Source, Evidence check, review gate, or human decision. Every failure report records the trigger, affected scope, state change, prohibited actions, user-visible output, and recovery path.

A failure in one selected source scope may allow independent scopes to continue, but it MUST NOT be hidden by an overall PASS. The run result is `PARTIAL` or `BLOCKED` when required scope is incomplete.

## 2. Source inventory and mapping

| Scenario / trigger | State and allowed behavior | Prohibited behavior | Output and recovery |
|---|---|---|---|
| Optional Git submodule not initialized | If the submodule contributes to the selected scope, mark that source scope `inaccessible` / inventory `partial`; continue independent scopes | Do not infer its files, contents, or commits | Report path and expected pinned SHA; ask user to initialize it or exclude that scope |
| Source inaccessible / permission denied | Mark affected Source blocked; retain known metadata only | Do not substitute a similarly named source or another revision | Report Source ID / reference and permission failure; retry only after access is restored |
| Checked-out commit differs from declared submodule pin | Mark that submodule source snapshot inconsistent; block analysis of that source scope | Do not silently analyze HEAD and claim it represents the declared pin | Report expected and actual full SHAs; restore the pin or explicitly authorize a new snapshot |
| Tracked Git source worktree is dirty | Block ingestion for that Git Source because its content cannot be bound to the pinned commit | Do not cite uncommitted content as evidence for the Manifest revision or trust its Discovery Snapshot | Report modified paths/status; require a clean checkout or an explicitly authorized new Git revision snapshot |
| Optional module/component boundary is unclear | Keep the proposed grouping `candidate` or `unknown`; continue independent repository analysis | Do not invent ownership or runtime boundaries | Record competing interpretations and source gaps; escalate only when the distinction materially affects the requested answer |
| Build/configuration variant is not inspected | Limit the claim to inspected variants or mark it `unknown` | Do not generalize one variant to all builds or deployments | Record the exact variant inspected and what remains unverified |

## 3. Evidence and generation

| Scenario / trigger | State and allowed behavior | Prohibited behavior | Output and recovery |
|---|---|---|---|
| Evidence locator does not resolve | Evidence `unverified` or `inaccessible`; claim cannot be verified | Do not fabricate line numbers or silently cite nearby code | Report Source ID, Revision ID, and locator; reopen the exact pinned revision through its Adapter |
| Conflicting source evidence | Mark evidence `conflicting`; claim `contradicted` or `unknown` | Do not choose the more convenient source without rationale | List both Source IDs, revisions, scopes, and unresolved interpretation; request an engineering decision |
| Only one side of an interface is found | Mark interface/relationship candidate or unknown | Do not assert confirmed provider-consumer behavior or direction | Report inspected side and missing counterpart; inspect other repository/configuration |
| Relationship direction unclear | Keep relationship unverified | Do not reverse or infer direction from naming alone | Record candidate endpoints and required evidence |
| Generation interrupted | Keep candidate `draft`; preserve completed canonical outputs and update the Analysis Plan task status | Do not mark partial pages accepted or infer that unsaved work completed | Save an optional partial Task Record only when needed to preserve findings not yet in canonical outputs; record the next action in the Analysis Plan run summary |
| Some selected source scopes fail | Mark the affected multi-source run `PARTIAL`; continue independent scopes | Do not claim complete synthesis across the selected sources | List successful, failed, and skipped scopes; retry failed scopes or narrow the declared scope |
| Sensitive information detected | Redact content; evidence may be redacted; stop copying affected excerpt | Never write credentials, tokens, private keys, or sensitive payloads into Wiki/reports | Report locator and redaction reason without exposing value; follow project secret-handling procedure |
| Context pressure approaches the host limit | Stop expanding scope; finish a safely completable logical unit and update its Analysis Plan status | Do not rely on automatic compaction as lossless memory; do not keep loading unrelated files | Save a partial Task Record only if verified findings cannot be recovered from canonical outputs; record the next action in the Analysis Plan run summary |
| Context is exhausted before a task completes | Set the single task status to `partial` or `blocked`; preserve verified findings and unresolved questions | Do not mark the task or declared scope complete; do not reconstruct missing details from memory | Update the Analysis Plan and save a partial Task Record only when canonical outputs do not preserve the required continuation context |
| Tool output is truncated or clipped | Mark the affected inspection incomplete and fetch the exact missing source range | Do not cite truncated output as complete evidence | Record the path/range and retry with smaller targeted reads; keep dependent claims unknown until resolved |
| An Analysis Task expands into multiple independent concerns | Stop scope expansion and create follow-up tasks with explicit objectives and dependencies | Do not keep broadening one task or create one task per source file | Update the Analysis Plan; retain the original task's completed/partial status and output references |
| Ingestion is interrupted | Continue later from Analysis Plan task statuses and canonical outputs after verifying source revisions and Wiki base | Do not assume an in-progress task completed; do not rerun all completed tasks by default | Read optional partial Task Records only where referenced; reconstruct missing findings from source and mark uncertain tasks partial |
| A source revision changes during Ingest | Mark affected Analysis Plan tasks and Evidence tied to changed paths/revisions stale; revalidate before combining findings from different revisions | Do not present findings from mixed revisions as if they describe one consistent snapshot | Refresh the Source Manifest under an authorized change, re-plan affected tasks, and record old/new immutable Revision IDs |

## 4. Quality gates and review

| Scenario / trigger | State and allowed behavior | Prohibited behavior | Output and recovery |
|---|---|---|---|
| Lint finds blocking structural/provenance errors | Change `lint_failed`; fix and rerun | Do not invoke human approval as a bypass | Lint findings with exact paths/locations; return to draft |
| Lint cannot execute a required check | Lint result `PARTIAL` / check `NOT RUN`; do not enter `pending_llm_review`; Change Status remains `draft` (or `lint_failed` if blocking findings exist); Run outcome `PARTIAL` or `BLOCKED` | Do not convert unavailable checks to PASS or write `BLOCKED` into Change Status | Record capability limitation; restore capability or obtain an explicit scope decision if the check is truly out of scope |
| AI Review phase inside Lint was not performed | Unified Lint Report records Review execution `NOT_RUN`; Review decision null; Change Status remains `pending_llm_review`; Run outcome `BLOCKED` | Do not claim overall PASS or proceed to human approval | Rerun code-wiki-lint and complete its AI Review phase in the current Agent context |

| AI Review section in the unified Lint Report does not match candidate/source revisions | Review execution status `INVALID`; Review decision null; Change Status remains `pending_llm_review`; Run outcome `BLOCKED` | Do not reuse the result against another candidate/source snapshot | Re-open the exact candidate and pinned sources, then rerun the complete Lint Skill |
| AI Review phase returns REVISE | Change `llm_changes_requested` | Do not proceed to human approval | Preserve the unified Lint Report; fix findings; rerun the complete Lint Skill |
| AI Review phase returns REJECT | Change `rejected` | Do not relabel the same candidate PASS | Preserve the unified Lint Report; a new attempt requires a new change ID |
| BLOCKER or MAJOR finding exists | PASS prohibited | Do not override with numeric score or waiver | Resolve finding or reject candidate |
| Human requests changes | Change `human_changes_requested`, then draft after acknowledgement | Do not publish or reuse prior approval | Record actionable requests; rerun affected gates and obtain a new decision |
| Human rejects | Change `rejected` (terminal) | Do not silently reopen or erase history | Preserve decision; create a new linked change ID for a materially new attempt |

## 5. Approval, update, and publication

| Scenario / trigger | State and allowed behavior | Prohibited behavior | Output and recovery |
|---|---|---|---|
| Wiki Diff changes after approval | Mark `approval_stale` | Do not reuse approval | Recompute diff digest; rerun affected gates and obtain new approval |
| Relevant source revision changes during review | Mark affected claims/evidence stale and approval stale if already granted | Do not publish against mixed source snapshots | Refresh manifest, revalidate affected claims, rerun gates |
| Unrelated source revision changes | Perform dependency-impact assessment | Do not invalidate or preserve approval without checking scope | Record proof of unaffected dependencies; otherwise invalidate conservatively |
| AI update conflicts with human edit | Pause affected page; report conflict | Do not overwrite or drop human text | Offer three-way merge proposal; human resolves; new diff must pass gates |
| Page deletion is proposed | Keep the current page accepted and represent the proposed deletion in a draft Change Set | Do not delete accepted knowledge automatically | Show references, dependent pages, source reason, and migration/redirect proposal for human decision |
| Evidence becomes stale | Mark evidence and dependent claims/pages stale | Do not present stale claims as current | Run impact analysis and revalidate |
| Query finds draft/unreviewed content | Exclude by default; optionally report a knowledge gap | Do not answer as accepted fact | Query only published knowledge by default; identify missing/unknown evidence |
| Query finds stale or contradicted claim | Exclude from unqualified factual answer; disclose status if useful | Do not silently use it as current verified knowledge | Cite the status and recommend revalidation |
| Publication action fails | Keep approved change unpublished; record failure | Do not claim published | Retry only after inspecting current branch and approval binding |
| Published content later found incorrect | Create corrective change or revert commit | Do not rewrite published history | Preserve audit chain and require normal quality/approval gates |

## 6. Run outcome

Binding and publication recovery failures follow docs/snapshot-binding.md and docs/publication-recovery.md. Missing/corrupt records or altered patches block automatic continuation; do not refresh expected hashes or reuse approval for a different snapshot. On interrupted publication, inspect prepared/observed commit IDs and the actual target before acting; reuse the original publication/event IDs, withhold incomplete new knowledge, and never repeat incorporation merely because the last command response/checkpoint is absent.

Maintenance-specific recovery follows docs/wiki-maintenance.md. A missing/incomplete index allows a disclosed read-only discovery fallback, but must be repaired before a new knowledge change passes required maintenance checks. Preserve existing AGENTS.md and log history on conflicts. If the full workflow package cannot be located, use the Wiki-local rules for read-only questions and report the missing dependency before knowledge mutation. If a log write is unauthorized or would alter a frozen snapshot, return/defer the event and report its persistence status; never fabricate a saved event or silently modify approved content.

Use one overall run outcome, stored separately from Change Set status:

- `PASS`: all required in-scope work and checks completed with no blocking findings.
- `PARTIAL`: some independent scopes or optional checks could not complete; limitations are explicit.
- `BLOCKED`: a required prerequisite or quality gate prevents safe continuation. The Change Set retains its current canonical status; for a blocked AI Review phase after deterministic Lint this is `pending_llm_review`.
- `FAIL`: a required deterministic check found an unresolved violation, or the AI Review phase returned REVISE / REJECT for the candidate.

`BLOCKED` is not a Change Set status, Review execution status, or AI Review decision. A PARTIAL or BLOCKED run cannot create accepted Wiki knowledge. An unavailable optional analysis tool alone does not make otherwise complete source understanding fail.

## 7. Source investigation limitations

- **Source / Revision mismatch:** stop inspection for the affected Source until its Adapter resolves the exact revision recorded in the Source Manifest. For Git, verify the checkout matches the full commit SHA.
- **Required source, configuration, or test is inaccessible:** mark only the affected finding/task unknown or partial; continue independent bounded tasks.
- **Module/component boundary or symbol identity is ambiguous:** preserve candidate/ambiguous status and competing evidence; do not force a grouping or merge identities.
- **Call target cannot be resolved:** preserve the call-site as unresolved; do not infer a callee from a matching name or comment.
- **Unsupported language construct, macro, conditional compilation, generated code, virtual dispatch, callback, or function pointer:** record the limitation and keep unverified edges unknown/unresolved.
- **Source locator cannot be reopened at the pinned Revision ID:** do not promote the related fact to verified.
- **Configuration / variant not inspected:** do not generalize findings to uninspected variants; keep them unknown.
- **Diagram evidence insufficient:** omit the diagram or mark it candidate with explicit gaps. Static calls do not prove runtime sequence.
