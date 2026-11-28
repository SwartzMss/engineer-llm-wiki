# AI Review Checklist

This checklist is an internal reference used by the AI Review phase inside skills/wiki-lint/SKILL.md. It is not a separately invoked Skill or a separate report. Use sections A-E for semantic review; deterministic checks are reported in the same Lint Report.

## A. Provenance and Claim-Evidence

- [ ] Snapshot binding identity/digest and complete patch/tree reconstruction match the review package.
- [ ] Every material claim is atomic, scoped, and has a stable Claim ID.
- [ ] Every material claim maps to specific supporting/contradicting/qualifying evidence.
- [ ] Source IDs and immutable Revision IDs are valid.
- [ ] Adapter-defined locators resolve at the exact pinned Revision ID.
- [ ] Evidence supports the exact claim, applicable scope, and relationship type.
- [ ] No fabricated source units, symbols, revisions, or locators.
- [ ] Sensitive source excerpts are omitted or safely redacted.

## B. Profile and task understanding

- [ ] For Ingest, selected Profile IDs match the Analysis Plan; for Update, they match the Update Report. The Change Set's affected Source / page scope is consistent with those tasks, and only the selected Profile guidance is applied.
- [ ] The system, product, source set, or scope is explained at the level required by the task and active Profiles.
- [ ] The main responsibilities, boundaries, workflows, interfaces, or behavior relevant to the objective are supported by source Evidence.
- [ ] Requirements, rationale, design proposals, implementation observations, and test results remain distinct kinds of Claims.
- [ ] Profile-specific concepts are included only when the task requires them and Evidence supports them; absent optional concepts are not treated as failures.
- [ ] The Wiki does not claim exhaustive Source, document, symbol, diagram, or relationship coverage without evidence.

## C. Variants and optional architecture

- [ ] Claims are scoped to the inspected Source revision and relevant Profile variants.
- [ ] Uninspected variants are not treated as equivalent to inspected variants.
- [ ] Optional domain-specific entities and architecture concepts are created only when the task requires them and evidence supports them.
- [ ] Cross-source relationships, when explicitly in scope, identify endpoints, direction, semantics, and source evidence.
- [ ] Different relationship semantics (such as build dependency, runtime dependency, communication, ownership, conformance, and lifecycle order) are not conflated.
- [ ] Diagrams and other derived / visual sources are interpreted according to their stated role and are qualified when their material elements cannot be supported.

## D. State and incremental update

- [ ] Claim and Evidence statuses are not confused with approval status.
- [ ] Page-Source Map links pages to Claims, Source / Revision pairs, and known source-native dependencies.
- [ ] Stale evidence invalidates affected claims/pages until revalidated.
- [ ] Approval is bound to the exact candidate diff/commit and relevant Source / Revision snapshots.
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
