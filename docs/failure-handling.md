# Failure Handling and Recovery

## 1. General rule

A failure must be visible, scoped, and recoverable. Never silently skip a repository, evidence check, review gate, or human decision. Every failure report records the trigger, affected scope, state change, prohibited actions, user-visible output, and recovery path.

A failure in one independent repository may allow work on other repositories to continue, but it MUST NOT be hidden by an overall PASS. The run result is `PARTIAL` or `BLOCKED` when required coverage is incomplete.

## 2. Source inventory and mapping

| Scenario / trigger | State and allowed behavior | Prohibited behavior | Output and recovery |
|---|---|---|---|
| Submodule not initialized | Mark repository `inaccessible` / inventory `partial`; continue independent repositories | Do not infer its files, processes, or commits | Report path and expected pinned SHA; ask user to initialize or provide access |
| Repository inaccessible / permission denied | Mark affected repository blocked; retain known metadata only | Do not substitute a similarly named remote or another branch | Report exact repository/path and permission failure; retry only after access is restored |
| Checked-out commit differs from submodule pin | Mark source snapshot inconsistent; block ingestion for that repository | Do not silently analyze HEAD and claim it represents the pinned superproject revision | Report expected and actual full SHAs; user must restore pin or explicitly authorize a new snapshot |
| Tracked source worktree is dirty | Block ingestion for that repository because source content cannot be bound to the pinned commit | Do not cite uncommitted content as evidence for the Manifest revision or trust its Discovery Snapshot | Report modified paths/status; require a clean checkout or an explicitly authorized new pinned snapshot |
| One repository contains multiple processes | Create separate candidate Process mappings | Do not equate repository = process | Record evidence for each mapping; request confirmation only for material ambiguity |
| One process spans repositories | Link all implementing repositories to one Process ID | Do not duplicate the process solely because it spans repositories | Record each repository's responsibility and evidence |
| Process boundary unclear | Keep mapping `candidate` or `unknown`; block unsupported integration edges | Do not invent process boundaries | Provide competing interpretations and evidence gaps for human confirmation |
| Profile evidence missing | Mark Process/Profile support `unknown` | Do not infer support from names, macros, directories, or build targets | Record which profile/source needs inspection |
| Only some profiles supported | Analyze confirmed profiles independently | Do not generalize one profile to others | Create pages only for confirmed/in-scope profiles; other profiles remain Unknown |
| Process page absent from a Manifest entry | Keep `wiki_coverage.status: pending`; LINT-015 fails when it is in scope | Do not infer intentional omission from an empty search or task completion | Create the canonical Process page or obtain an explicit Human Decision approving omission |
| Process deliberately omitted | Require `intentionally_omitted`, a reason, and a resolvable approving Process Omission Decision | Do not treat an AI-generated rationale or unknown mapping as authorization | Resolve the decision reference and rerun LINT-015 |
| Process deferred | Require `deferred`, a reason, and a real follow-up Analysis Task ID; selected-scope completeness remains FAIL | Do not count deferred work as complete | Resume the follow-up task and update the disposition when resolved |
| Manifest schema v1 or missing `process_inventory` / `wiki_coverage` | Keep legacy provenance readable but fail Process Coverage Lint until explicit schema-v2 migration | Do not mass-mark old entries documented/omitted or assume source discovery was complete | Add an honest process_inventory discovery record and a verified disposition for every Process; recompute the manifest digest |

## 3. Evidence and generation

| Scenario / trigger | State and allowed behavior | Prohibited behavior | Output and recovery |
|---|---|---|---|
| Evidence locator does not resolve | Evidence `unverified` or `inaccessible`; claim cannot be verified | Do not fabricate line numbers or silently cite nearby code | Report repository, commit, path, locator; re-open exact pinned revision |
| Conflicting source evidence | Mark evidence `conflicting`; claim `contradicted` or `unknown` | Do not choose the more convenient source without rationale | List both sources, scope, revision, and unresolved interpretation; request engineering decision |
| Only one side of an interface is found | Mark interface/relationship candidate or unknown | Do not assert confirmed provider-consumer behavior or direction | Report inspected side and missing counterpart; inspect other repository/configuration |
| Relationship direction unclear | Keep relationship unverified | Do not reverse or infer direction from naming alone | Record candidate endpoints and required evidence |
| CMake configure unavailable/fails | Record DOT as unavailable with environment/error context; continue other analysis | Do not block unrelated ingestion or invent a graph | Report command/configuration/toolchain limitation; retry only with representative setup |
| Graphviz generation fails | Record failure; build-graph check NOT RUN | Do not infer target graph from incomplete logs | Report CMake configure status and Graphviz error; optional unless target dependency is essential to the task |
| Generation interrupted | Keep candidate `draft`; preserve completed canonical outputs and update the Analysis Plan task status | Do not mark partial pages accepted or infer that unsaved work completed | Save an optional partial Task Record only when needed to preserve findings not yet in canonical outputs; record the next action in the Analysis Plan run summary |
| Some repositories fail | Mark run `PARTIAL`; continue independent scopes | Do not claim complete System architecture | List successful, failed, skipped repositories; retry failed scopes |
| Sensitive information detected | Redact content; evidence may be redacted; stop copying affected excerpt | Never write credentials, tokens, private keys, or sensitive payloads into Wiki/reports | Report locator and redaction reason without exposing value; follow project secret-handling procedure |
| Context pressure approaches the host limit | Stop expanding scope; finish a safely completable logical unit and update its Analysis Plan status | Do not rely on automatic compaction as lossless memory; do not keep loading unrelated files | Save a partial Task Record only if verified findings cannot be recovered from canonical outputs; record the next action in the Analysis Plan run summary |
| Context is exhausted before a task completes | Set the single task status to `partial` or `blocked`; preserve verified findings and unresolved questions | Do not mark the task or Process complete; do not reconstruct missing details from memory | Update the Analysis Plan and save a partial Task Record only when canonical outputs do not preserve the required continuation context |
| Tool output is truncated or clipped | Mark the affected inspection incomplete and fetch the exact missing source range | Do not cite truncated output as complete evidence | Record the path/range and retry with smaller targeted reads; keep dependent claims unknown until resolved |
| An Analysis Task expands into multiple independent concerns | Stop scope expansion and create follow-up tasks with explicit objectives and dependencies | Do not keep broadening one task or create one task per source file | Update the Analysis Plan; retain the original task's completed/partial status and output references |
| Ingestion is interrupted | Continue later from Analysis Plan task statuses and canonical outputs after verifying source revisions and Wiki base | Do not assume an in-progress task completed; do not rerun all completed tasks by default | Read optional partial Task Records only where referenced; reconstruct missing findings from source and mark uncertain tasks partial |
| Source revision changes during ingestion | Mark affected Analysis Plan tasks and Evidence tied to changed paths/revisions stale; revalidate before integration | Do not combine findings from mixed revisions as if they describe one snapshot | Refresh the Source Manifest under an authorized change, re-plan affected tasks, and record old/new full SHAs |

## 4. Quality gates and review

| Scenario / trigger | State and allowed behavior | Prohibited behavior | Output and recovery |
|---|---|---|---|
| Lint finds blocking structural/provenance errors | Change `lint_failed`; fix and rerun | Do not invoke human approval as a bypass | Lint findings with exact paths/locations; return to draft |
| Lint cannot execute a required check | Lint result `PARTIAL` / check `NOT RUN`; do not enter `pending_llm_review`; Change Status remains `draft` (or `lint_failed` if blocking findings exist); Run outcome `PARTIAL` or `BLOCKED` | Do not convert unavailable checks to PASS or write `BLOCKED` into Change Status | Record capability limitation; restore capability or obtain an explicit scope decision if the check is truly out of scope |
| Host lacks native Subagent delegation / isolation cannot be proven | Review execution status `NOT_RUN`; Review decision null; Change Status remains `pending_llm_review`; Run outcome `BLOCKED` | Do not write `BLOCKED` into Change Status; do not ask the user to open a manual second session or fall back to same-context review | Report the missing host capability; enable native Subagent delegation before retrying |
| Subagent invocation fails, times out, or returns no completed report | Review execution status `NOT_RUN`; Review decision null; Change Status remains `pending_llm_review`; Run outcome `BLOCKED` | Do not write `BLOCKED` into Change Status; do not treat an accepted/running invocation as a completed review or use same-context fallback | Preserve invocation error/run ID; retry with a new isolated Subagent after the host issue is resolved |
| Subagent report snapshot binding does not match candidate/source revisions | Review execution status `INVALID`; Review decision null; Change Status remains `pending_llm_review`; Run outcome `BLOCKED` | Do not write `BLOCKED` into Change Status or reuse the report against another candidate/source snapshot | Rebuild immutable Review Package and launch a new Subagent invocation |
| LLM Review returns REVISE | Change `llm_changes_requested` | Do not proceed to human approval | Preserve report; fix findings; rerun Lint and automatically delegate a new independent Review Subagent |
| LLM Review returns REJECT | Change `rejected` | Do not relabel the same candidate PASS | Preserve rejection report; a new attempt requires a new change ID |
| BLOCKER or MAJOR finding exists | PASS prohibited | Do not override with numeric score or waiver | Resolve finding or reject candidate |
| Human requests changes | Change `human_changes_requested`, then draft after acknowledgement | Do not publish or reuse prior approval | Record actionable requests; rerun affected gates and obtain a new decision |
| Human rejects | Change `rejected` (terminal) | Do not silently reopen or erase history | Preserve decision; create a new linked change ID for a materially new attempt |

## 5. Approval, update, and publication

| Scenario / trigger | State and allowed behavior | Prohibited behavior | Output and recovery |
|---|---|---|---|
| Wiki Diff changes after approval | Mark `approval_stale` | Do not reuse approval | Recompute diff digest; rerun affected gates and obtain new approval |
| Relevant source commit changes during review | Mark affected claims/evidence stale and approval stale if already granted | Do not publish against mixed source snapshots | Refresh manifest, revalidate affected claims, rerun gates |
| Unrelated source commit changes | Perform dependency-impact assessment | Do not invalidate or preserve approval without checking scope | Record proof of unaffected dependencies; otherwise invalidate conservatively |
| AI update conflicts with human edit | Pause affected page; report conflict | Do not overwrite or drop human text | Offer three-way merge proposal; human resolves; new diff must pass gates |
| Page deletion is proposed | Keep the current page accepted and represent the proposed deletion in a draft Change Set | Do not delete accepted knowledge automatically | Show references, dependent pages, source reason, and migration/redirect proposal for human decision |
| Process appears removed or renamed | Set lifecycle_status to deprecated_candidate pending human confirmation | Do not erase historical Process page or ID automatically | Confirm replacement/retirement with owner; only then set lifecycle_status to retired_confirmed, preserve the old Process ID, and link its successor |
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
- `BLOCKED`: a required prerequisite or quality gate prevents safe continuation. The Change Set retains its current canonical status; for a post-Lint Review block this is `pending_llm_review`.
- `FAIL`: a required deterministic check found a violation that has not been corrected.

`BLOCKED` is not a Change Set status, Review execution status, or LLM review decision. A PARTIAL or BLOCKED run cannot create accepted Wiki knowledge. A failed optional CMake DOT attempt alone does not make an otherwise complete ingestion fail.

## 7. Optional external provider failures

- **External provider not installed, not configured, or not selected:** normal. Run bounded source inspection; do not mark Code Analysis NOT_RUN or partial solely because no provider exists.
- **Optional provider invocation fails or its schema/provenance is invalid:** reject only the affected provider artifact and continue with source inspection where possible.
- **Optional provider workspace expires:** rerun only if its artifacts are genuinely needed; never cite a vanished temporary path.
- **Repository / commit mismatch:** block Code Analysis for the affected Repository until the checkout matches the Source Manifest.
- **Required source, configuration, or test is inaccessible:** mark only the affected finding/task unknown or partial; continue independent bounded tasks.
- **Module boundary or symbol identity is ambiguous:** preserve candidate/ambiguous status and the competing evidence; do not force a grouping or merge identities.
- **Call target cannot be resolved:** preserve the call-site as unresolved; do not infer a callee from a matching name or comment.
- **Unsupported language construct, macro, conditional compilation, generated code, virtual dispatch, callback, or function pointer:** record the limitation and keep unverified edges unknown/unresolved.
- **Source locator cannot be reopened at the pinned commit:** do not promote the related fact to verified.
- **Configuration / Profile not inspected:** do not generalize findings to QNX, Android, and Linux-TBOX; keep uninspected variants Unknown.
- **Diagram evidence insufficient:** omit the diagram or mark it candidate with explicit gaps. Static calls do not prove runtime sequence.
