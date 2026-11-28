# AI Review Checklist

## A. Provenance and Claim-Evidence

- [ ] Snapshot binding identity/digest and complete patch/tree reconstruction match the review package.
- [ ] Every material claim is atomic, scoped, and has a stable Claim ID.
- [ ] Every material claim maps to specific supporting/contradicting/qualifying evidence.
- [ ] Repository IDs and full commit SHAs are valid.
- [ ] Paths and line/symbol/configuration locators resolve at the pinned revision.
- [ ] Evidence supports the exact claim, applicable scope, and relationship type.
- [ ] No fabricated files, symbols, commits, or line numbers.
- [ ] Sensitive source excerpts are omitted or safely redacted.

## B. Repository understanding

- [ ] The repository purpose, major responsibilities, and important boundaries are explained at the level required by the task.
- [ ] Important entry points and main execution/data paths are supported by source evidence.
- [ ] Dependencies, interfaces, configuration, build/test conventions, and constraints are described only when relevant and evidenced.
- [ ] Optional Module / Component groupings are justified by implementation evidence, not directory names alone.
- [ ] Important error paths, timeouts, resource ownership, and lifecycle behavior are not omitted when material to the requested scope.
- [ ] The Wiki does not claim exhaustive file, symbol, or call-graph coverage without evidence.

## C. Variants and optional architecture

- [ ] Claims are scoped to the inspected repository revision and relevant build/configuration variants.
- [ ] Uninspected variants are not treated as equivalent to inspected variants.
- [ ] Optional domain-specific entities and architecture concepts are created only when the task requires them and evidence supports them.
- [ ] Cross-repository relationships, when explicitly in scope, identify endpoints, direction, semantics, and source evidence.
- [ ] Runtime dependencies, communication, build configuration, and source-level calls are not conflated.
- [ ] Diagrams are omitted or explicitly qualified when their material edges cannot be supported.

## D. State and incremental update

- [ ] Claim and Evidence statuses are not confused with approval status.
- [ ] Page-Source Map links pages to claims, source paths/revisions, and known dependent pages.
- [ ] Stale evidence invalidates affected claims/pages until revalidated.
- [ ] Approval is bound to the exact candidate diff/commit and relevant source snapshot.
- [ ] Any material post-approval change invalidates approval.
- [ ] AI updates preserve human edits and stop on overlapping conflicts.

## E. AI Review quality and limitations

- [ ] Lint checks and NOT RUN checks are explicitly reported.
- [ ] Review mode is recorded as `same_context_self_review`; the report does not claim independence.
- [ ] The current Agent re-opened and inspected source evidence directly.
- [ ] No unsupported certainty, invented rationale, or material contradiction.
- [ ] Findings are classified BLOCKER, MAJOR, MINOR, or INFO.
- [ ] BLOCKER/MAJOR findings prevent PASS.
- [ ] Reviewer limitations and uninspected scope are explicit.

## F. Human approval and publication

Check completed steps only; before human review, approval/publication items below are pending rather than prerequisites for the AI Review PASS. Follow docs/human-escalation-policy.md: human review is decision-focused and batch-level, not per-record confirmation.

- [ ] Human reviewer inspected the exact bound Wiki Diff and changed-page scope.
- [ ] Source Manifest and relevant source revisions are available and the reviewer inspected the scope relevant to any escalated decision.
- [ ] Lint and AI Review reports were inspected.
- [ ] Genuine human decisions are consolidated with impact, evidence, and safe fallback; non-blocking Unknowns are explicitly listed.
- [ ] The reviewer did not need to manually re-validate every optional entity, symbol, relationship, or locator that passed deterministic checks and AI Review.
- [ ] One human decision applies to the exact Change Set: approve / request_changes / reject.
- [ ] Decision record binds reviewer, timestamp, diff/Wiki commit, source snapshot, reports, comments, and waivers.
- [ ] Publication waits for explicit human authorization.
- [ ] The publication plan/progress references bind the same candidate, target, and actual authorization; interrupted publication cannot become query-visible before a verified completion receipt.
- [ ] Rejected candidates and prior decisions remain in audit history.

## G. Maintenance and captured knowledge

- [ ] Destination instructions locate the Wiki and full workflow package and preserve the same trust/publication boundaries.
- [ ] Index summaries add no unsupported claims; page/change visibility matches the reviewed snapshot.
- [ ] Related knowledge pages are navigable through contextual links, with intentional standalone pages explained.
- [ ] Operation history preserves prior entries and does not claim unobserved outcomes or modify frozen snapshots.
- [ ] Captured query findings have an authorized scope, avoid duplicate pages, and use original evidence rather than treating the prior answer as proof.
- [ ] Query-capture changes retain ordinary candidate/review/publication states even when source commits are unchanged.
