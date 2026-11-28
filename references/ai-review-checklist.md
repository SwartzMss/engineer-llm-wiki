# AI Review Checklist

This checklist is an internal reference used by the AI Review phase inside skills/code-wiki-lint/SKILL.md. It is not a separately invoked Skill or a separate report. Use sections A-E for semantic review; deterministic checks are reported in the same Lint Report.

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

## F. Review decision and limitations

- [ ] Review mode is recorded as same_context_self_review; the report does not claim independence.
- [ ] The current Agent re-opened and inspected source evidence directly.
- [ ] Findings are classified BLOCKER, MAJOR, MINOR, or INFO.
- [ ] BLOCKER/MAJOR findings prevent PASS.
- [ ] Reviewer limitations and uninspected scope are explicit.
- [ ] The AI Review result is recorded in the unified Lint Report and bound to the same candidate/source snapshot.
