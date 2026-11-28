# Risk-Based Human Escalation and Batch Review

## 1. Purpose

Human-in-the-loop is a decision and governance boundary, not a requirement for a person to validate every generated symbol, relation, claim, or page.

The workflow MUST use available deterministic checks to automate repeatable validation where possible, use a deliberate same-context AI Review pass for semantic challenge, and involve a human only for material engineering decisions, unresolved high-impact risks, and the final Change Set decision.

This policy does not weaken source evidence, mandatory checks, snapshot binding, AI Review, human approval, or explicit publication authorization. It introduces no new canonical workflow states.

## 2. Three assurance layers

| Layer | Owner | Responsibility | Human action |
|---|---|---|---|
| Deterministic validation | Extractor, Git, available scripts/tools, and Lint | Verify syntax facts, revisions, paths/locators, schemas, IDs, references, checksums, links, and other mechanically decidable constraints | None for checks that pass |
| Semantic verification | Current Agent after generation, in a read-only same-context AI Review pass | Interpret responsibilities, module boundaries, call targets, relationships, lifecycle, configuration differences, and evidence fit; identify omissions and contradictions | Only unresolved decisions that meet an escalation trigger |
| Engineering decision and governance | Authorized human | Resolve domain decisions that cannot be established from available evidence; approve/reject the exact Change Set; authorize publication separately | One batch-level decision per immutable Change Set, plus any explicitly listed domain decisions |

A deterministic check that was required but could not run remains NOT RUN and blocks the relevant gate. Human approval cannot waive missing mandatory checks or turn an unverified fact into a verified one.

The Generation Agent MUST correct fixable findings itself and rerun the required gates. A finding is not automatically a human question merely because it is classified as MAJOR or BLOCKER. Blocking findings must be corrected or the candidate rejected; a human cannot waive fabricated evidence or a mandatory check that did not run.

## 3. Human escalation criteria

Escalate an item only when bounded source inspection and AI Review cannot resolve it, and a human decision is necessary to establish the intended engineering model or accept a material risk.

| Escalate when | Examples | Expected human decision |
|---|---|---|
| A material ownership or boundary decision cannot be derived from source | A module/component boundary changes responsibility, API ownership, or an external contract | Confirm the authoritative boundary, or keep the mapping unknown |
| Configuration or environment applicability needs authoritative project knowledge | Support for a build, runtime, or deployment configuration cannot be established from inspected source/configuration and the Wiki must make a support claim | Confirm the applicable configuration or leave its scope Unknown |
| A high-impact architecture interpretation remains ambiguous | Lifecycle ownership, API contract, startup sequence, security boundary, privilege model, concurrency, or resource ownership has conflicting evidence | Select/confirm the engineering interpretation, or defer the claim |
| Authoritative sources conflict | Source, build/runtime configuration, tests/traces, and maintained engineering documentation materially disagree | Identify the authoritative source or leave the claim contradicted/unknown |
| A destructive or historical decision is proposed | Module/service retirement, identity replacement, accepted-page deletion, or incompatible migration | Confirm the lifecycle/migration decision |
| Human-authored content conflicts with generated changes | AI and human edits overlap semantically and cannot be safely three-way merged | Resolve or authorize the proposed merge |
| Scope or acceptance criteria require owner input | The requested result depends on an unstated project scope, supported version, target environment, or unavailable project decision | Clarify the minimum required scope |

Do not escalate a question solely because the model is uncertain. First inspect the smallest relevant source/configuration/test scope, record the evidence and limitation, and let the AI reviewer challenge the conclusion.

## 4. Cases that do not require individual human confirmation

The following MUST remain in the automated or AI-reviewed workflow unless they trigger a material decision above:

- Parser-extracted files, namespaces, classes, declarations, definitions, and source locators whose provenance and integrity checks pass.
- Routine Components, Functions, and Relations do not require separate human confirmation.
- Routine Module / Component groupings whose uncertain boundary does not change ownership, interface, lifecycle, or another material architecture decision.
- Unresolved syntactic call sites, overloads, virtual dispatch, callbacks, function pointers, macro branches, or include targets. Preserve them as unresolved/unknown with exact scope and evidence; do not guess.
- Uninspected build, runtime, or deployment variants. Keep them Unknown and do not generalize findings to them.
- Relevance-scoped inventory omissions that are explicitly declared and do not violate the task's acceptance criteria.
- Non-blocking detail gaps, optional diagrams, wording, or presentation improvements.
- Findings that the Generation Agent can correct using available evidence and tools.

An unknown, candidate, ambiguous, or unresolved value is not by itself a request for human input and is not automatically a gate failure. It becomes blocking only when it prevents a declared acceptance criterion, makes a material claim misleading, or leaves a required high-impact decision unresolved.

Do not promote unknown content to verified merely to reduce the number of escalations.

## 5. Escalation workflow

1. **Investigate first.** The Generation Agent performs bounded source/configuration/test inspection and checks existing accepted knowledge.
2. **Record uncertainty precisely.** Preserve competing interpretations, source locators, configuration/scope, impact, and why the evidence is insufficient.
3. **Run AI Review.** The current Agent critically challenges its generated material claims and classifies whether a human decision is genuinely required.
4. **Remediate automatically where possible.** Fix mechanical and evidence defects, remove unsupported claims, narrow scope, or retain an explicit Unknown. Rerun the complete Lint Skill against the new snapshot when content changes.
5. **Consolidate questions.** Present all genuine decisions together in the Human Review Summary. Each item states the decision needed, impact, evidence, and safe fallback if no decision is supplied.
6. **Do not block unrelated work.** A localized unresolved item limits only the affected claim/task/configuration scope unless it invalidates the declared Change Set acceptance criteria.
7. **If no decision is supplied.** Keep the item candidate/unknown and report the resulting scope limitation. Do not infer an answer or repeatedly ask for the same confirmation.

The workflow SHOULD avoid interrupting generation for non-blocking questions. Ask during execution only when the missing answer is a hard prerequisite and no safe bounded continuation exists.

## 6. Batch-level human review

Human approval is performed once for the exact immutable Change Set, not separately for each page, Claim, Component, or Relation.

The Human Review Summary MUST lead with:

1. Change purpose, scope, and exact candidate diff/binding.
2. The unified Lint outcome and both internal phase results, including blocking findings and checks not run.
3. A concise summary of what Deterministic Lint validated and what the AI Review phase checked.
4. Only the decisions that genuinely require a human, grouped by topic/owner where practical.
5. Non-blocking Unknowns, unresolved relations, excluded scope, and accepted limitations.
6. Links/references to detailed Claim-Evidence and source records for drill-down.

The human reviewer MUST have access to the exact diff and supporting records. The reviewer should focus detailed evidence inspection on escalated/high-impact items and use the gate reports for routine checks; the reviewer is not expected to manually re-parse every Component or reopen every mechanically validated locator.

If a Change Set combines unrelated scopes that require different engineering authorities or independent approval decisions, split it before freezing where practical. Do not turn a single Change Set into per-page approvals.

One human approve, request_changes, or reject decision applies to the bound Change Set snapshot and its declared scope. Approval remains bound to the exact diff, base/candidate revision, Source Manifest, relevant source revisions, and report IDs.

## 7. Approval and publication remain mandatory

A Change Set may be presented for human approval only when all required deterministic checks pass and AI Review returns a valid PASS. No unresolved BLOCKER or MAJOR finding may remain.

A human may accept explicitly disclosed non-blocking Unknowns and bounded limitations when they do not violate the Change Set's acceptance criteria. The decision record must identify material accepted limitations; it must not relabel them as verified.

Human approval and publication authorization are separate:

- approve accepts the exact reviewed Change Set.
- Explicit publication authorization permits the approved snapshot to be published.
- No Skill or Coding Agent may self-approve, merge, or publish.

Follow docs/quality-gate.md, docs/human-review.md, docs/state-machine.md, and docs/publication-recovery.md for the canonical gate and state transitions.
