# Human Review, Approval, and Publication

## 1. Responsibility boundary

The quality gates have different responsibilities. The single wiki-lint invocation contains deterministic checks and a same-context AI Review phase; this is a self-review, not independent verification:

| Gate | Owner | Responsibility | Can approve publication? |
|---|---|---|---|
| Unified Lint | wiki-lint / current Agent | Deterministic structure/provenance checks plus AI semantic review | No |
| Human Review | Authorized human reviewer | Judge engineering correctness, usefulness, unresolved risk, and exact proposed diff | Yes, for the reviewed snapshot |

An AI Review PASS recorded inside the unified Lint Report is not a human approval. A human approval does not excuse missing required evidence or a skipped AI Review phase. The current Agent must complete the phase and disclose that it shares context with generation. If it is not performed, set Review execution status to NOT_RUN, leave Review decision null, keep Change Status at pending_llm_review, and set Run outcome to BLOCKED; do not present the candidate for human approval.

## 2. Required review package

Before human review, present one immutable candidate package using references/human-review-summary-template.md. It must contain:

- change ID and purpose;
- base Wiki commit and candidate Wiki commit, or exact patch digest;
- changed page list and page IDs;
- Source Manifest version/digest;
- relevant Source IDs and immutable Revision IDs;
- Claim-Evidence mapping and Page-Source Map entries for all material changed claims, available for drill-down;
- Lint report, blocking findings, and checks not executable;
- AI Review findings and disposition from the unified Lint Report;
- one consolidated list of genuine human decisions, with impact, evidence, and safe fallback;
- non-blocking Unknowns, unresolved relations, stale evidence, contradictions, and explicitly excluded scope;
- impact analysis for dependent pages;
- prior human decisions and change-request dispositions, if any;
- administrative changes (entry instructions, index, and pre-freeze log events), query-capture origin when applicable, and intended publication metadata transitions. Index summaries must not promote candidate content before publication.

The exact diff and supporting evidence must be accessible. The summary is a navigation and decision aid, not a substitute for the bound candidate.

## 3. Batch-level review; no item-by-item confirmation

Human approval applies once to the exact immutable Change Set. Do not request separate approval for every page, Claim, Module, Component, Function, or Relation.

The reviewer should:
- review the exact diff and changed-page scope at Change Set level;
- focus detailed source/evidence inspection on escalated or high-impact decisions, material contradictions, and prior unresolved findings;
- use the deterministic and AI Review sections of the unified Lint Report for routine mechanical and semantic checks;
- review the consolidated Unknowns and limitations, deciding whether any violates the stated acceptance criteria;
- make one approve, request_changes, or reject decision for the bound Change Set.

Routine source findings and source locators that pass deterministic validation do not need manual reconfirmation. A non-blocking Unknown can remain Unknown; the human is not required to invent or resolve an answer. If a required decision is not supplied, preserve the affected item as candidate/unknown and limit only the dependent scope. Do not repeatedly ask for the same non-blocking confirmation.

Follow docs/human-escalation-policy.md for escalation triggers and non-escalation cases.

## 4. Human decisions

### Approve

Use only when the reviewer has inspected the exact diff and review package, all required gates have passed, and remaining limitations are explicitly accepted.

Record the approval binding described in docs/state-machine.md. Approval applies only to that exact snapshot and scope.

### Request Changes

Use when the candidate is potentially acceptable but needs correction or more evidence.

The decision record MUST include actionable findings, affected pages/claims, expected correction, and whether source investigation is required. Return the change set to `draft`; retain the request and previous reports. After changes, rerun the complete Lint Skill for the impact scope and request a new human decision.

### Reject

Use when the candidate is unsuitable, the underlying analysis is unreliable, or the proposed scope should not be accepted.

A rejected candidate is immutable audit history. Do not silently reopen or rewrite it. A materially new attempt gets a new change ID and links to the rejected predecessor.

## 5. Approval binding

The canonical format, durable registry, references, per-gate validation, and archival rules are in docs/snapshot-binding.md and references/snapshot-binding-template.md. They apply to both commit-backed and patch-backed candidates. Resolve and verify the exact binding before running the Lint Skill, human approval, or publication; missing/damaged bindings block those gates.

A human approval record MUST include:

- `human_decision_id`;
- `change_id`;
- `snapshot_binding_ref` and externally recorded `snapshot_binding_sha256`;
- `decision`;
- `reviewer` (human identity as configured by the project);
- `timestamp`;
- `base_wiki_commit`;
- `candidate_wiki_commit` or `diff_digest`;
- `changed_page_ids`;
- `source_manifest_version` and `source_manifest_digest`;
- relevant `source_revisions` (Source IDs and immutable Revision IDs);
- `lint_report_id` and `lint_report_digest` for the unified report containing both deterministic and AI Review results;
- `comments`;
- `waivers` with explicit reason, scope, and expiry/revalidation condition where applicable.

A waiver cannot override fabricated evidence, a BLOCKER, or a mandatory gate that did not run.

For reproducible binding, compute `source_manifest_digest` as SHA-256 over the exact UTF-8 bytes (LF line endings) of the committed `wiki/_meta/source-manifest.yaml`. Compute `diff_digest` as SHA-256 over the exact output bytes of `git diff --binary --no-ext-diff --no-renames <base_wiki_commit> <candidate_wiki_commit>`. The Change Set and Human Decision record must store the same values.

### Uncommitted candidates and binding storage

For an uncommitted candidate, hash the exact manifest bytes in the frozen candidate. Build the complete binary patch against the base commit using an **isolated temporary Git index**, seeded from that base and populated with every in-scope candidate addition, modification, and deletion. Generate `git diff --cached --binary --no-ext-diff --no-renames <base_wiki_commit>` with that temporary index, save its exact bytes, and hash those bytes with SHA-256. Do not alter the user's staging area. A plain worktree diff that omits untracked files is not a complete binding.

Store the patch, base revision, patch digest, manifest digest, file scope, and source revisions in an immutable **binding record outside the candidate snapshot**. The candidate Change Set may name this record with `snapshot_binding_ref` established before freezing; its inline `candidate_wiki_commit` and `diff_digest` may remain null to avoid embedding a digest inside its own preimage. Review and human decision records must reference and repeat the resolved binding values, not interpret null as proof. If no complete binding is available, candidate-only output is allowed but cannot proceed to approval/publication.

The same external-record rule applies to commit-backed candidates: candidate content and report/state progress are distinct. After freezing, write reports and live Change Set progress to the authorized registry resolved from `snapshot_binding_ref`. The frozen draft Change Set is an initial snapshot, not a mutable progress file. Canonical `_meta/changes/<change-id>/` paths are archival destinations when those records can be incorporated without rewriting the reviewed snapshot. Do not attempt to include a commit's own SHA or a patch's own digest inside that frozen commit/patch.

Any candidate content change requires a new binding and revalidation. Reports must identify which binding they reviewed; a subsequent audit commit does not silently become the reviewed candidate.

## 6. Approval invalidation

Set change status to `approval_stale` if:

- candidate content, diff digest, or candidate commit changes;
- a changed page is added/removed or the reviewed scope changes;
- a relevant source revision or Evidence locator changes;
- relevant Source Manifest mappings change;
- a new contradiction or blocking finding appears;
- the base revision changes in a way that alters the reviewed result.

If only unrelated Sources change, preserve approval only after recording a dependency-impact assessment proving that the approved pages and their Source snapshots are unaffected. When uncertain, invalidate conservatively.

An approval is never transferred to a new commit merely because the text appears similar.

## 7. AI edits and human edits

- AI-generated changes MUST be prepared as a proposed diff on a separate Wiki branch/worktree.
- Never overwrite uncommitted human changes.
- Never discard a human-authored section merely because it is absent from generated output.
- Before applying an update, compare the current page with the last accepted base and identify human modifications.
- If AI and human edits touch the same semantic section or claim, stop automatic application and report a merge conflict.
- If edits are disjoint, a three-way merge may be proposed, but the resulting diff must be reviewed as a new candidate.
- Preserve human wording and decisions unless the human explicitly authorizes replacement.
- Record the origin of substantive human edits in the page-source map or decision history when it affects future update behavior.

## 8. Publication and rollback

Execute and resume publication under docs/publication-recovery.md using the immutable plan and durable external progress record. Record the target, approval/authorization, prepared and observed commits before/after side effects. A retry verifies actual Git state and completes only missing steps; it never repeats incorporation or creates a duplicate publication event. Every published change carries `publication_record_ref`; Query withholds its knowledge until the matching receipt is complete and verified.

Approval and publication are separate events. Approval alone does not start publication or create a publication progress record.

- Approval means the exact candidate is accepted by a human.
- Publication means the approved candidate is explicitly incorporated into the accepted Wiki branch.
- No Skill may push, merge, or publish without explicit authorization for that action.
- Record the publication commit and link it to the approval decision.
- Include exact per-page Page-Source Map `content_status` transitions in the reviewed publication plan. Finalize them atomically with page/change/index states, preserving all knowledge and dependency fields; page/Map status mismatch blocks completion.
- Finalize only the administrative transitions declared in the reviewed package and covered by publication authorization: page/change publication status, the corresponding index placement/status, and bound decision/report/publication records. Preserve the frozen candidate and its binding; retain these transitions as a separately identifiable audit change. Do not alter page bodies, Claim/Evidence, source revisions, scope, or index summary wording under this allowance. Any such knowledge change requires a new candidate and review. If finalization is incomplete, report publication as incomplete rather than serving the new content as accepted knowledge.
- Record the observed publication event only after success. Follow docs/wiki-maintenance.md to keep post-freeze log/report writes outside the approved candidate; never append an event and silently treat the altered diff as already approved.
- If a published change is later found incorrect, create a corrective change or revert commit. Do not rewrite published Git history.
- Mark a previous published Change Set superseded only after replacements/reverts are published and no current accepted or stale page version still names that Change Set as its owner. A partial replacement leaves the old Change Set published so its remaining pages stay queryable; replace ownership only on the pages actually updated. Retain prior publication receipts and history.

## 9. Audit retention

Keep rejected candidates and unified Lint Reports (including AI Review findings), request-change decisions, approvals, waivers, and publication records. Do not delete failed history to make the current Wiki appear clean. Apply the repository's Private visibility and secret-redaction rules to all audit artifacts.
