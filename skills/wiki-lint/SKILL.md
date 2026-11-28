---
name: wiki-lint
description: Run the shared Wiki quality gate for a declared Source / Knowledge Profile scope: deterministic structure/provenance checks followed by same-context AI semantic review.
---

# wiki-lint

## Goal

Run the complete quality gate for a candidate Engineering Wiki through one entry point, using the exact Source / Profile / question scope declared by the Ingest or Update run.

Lint consists of two ordered internal phases:
1. **Deterministic Lint** — validate structure, schema, provenance, evidence references, mappings, links, and workflow state.
2. **AI Review** — after Deterministic Lint PASS, critically re-open the exact candidate and pinned source evidence to challenge factual correctness, evidence fit, omissions, scope, and contradictions.

Both phases run by default in one invocation of this Skill and produce one unified Lint Report. AI Review is a same-context self-review by the current Agent, not independent verification.

## Normative references

Follow docs/skill-contracts.md, docs/knowledge-profiles.md, docs/ai-review-execution.md, docs/wiki-schema.md, docs/question-driven-extraction.md, docs/claim-evidence-model.md, docs/state-machine.md, docs/quality-gate.md, docs/human-escalation-policy.md, docs/failure-handling.md, docs/language-policy.md, and docs/wiki-maintenance.md. Load only the Profile guidance files identified by the candidate Change Set and its Analysis Plan. This Skill is Profile-neutral.

Use:
- references/lint-report-template.md for the single combined report;
- references/ai-review-checklist.md for the internal AI Review phase.

Follow docs/snapshot-binding.md to verify the exact candidate before relying on frozen-snapshot data.

## Inputs

- Candidate Wiki tree and base revision.
- Source Manifest schema v4 (source-neutral), with valid Source IDs and immutable Revision IDs.
- Claim-Evidence records.
- Page-Source Map.
- Change Set and declared Source / Profile / page scope, using the Profile IDs recorded by the Ingest / Update run.
- Source Adapter access or source locator access when available.
- Snapshot binding reference and expected digest when the candidate is frozen.

Missing required inputs make affected deterministic checks FAIL or PARTIAL according to whether the missing input is a schema violation or an unavailable capability. A missing/corrupt/mismatched snapshot binding blocks any phase that relies on that frozen candidate.

## Execution

### 0. Establish scope and snapshot

1. Confirm the requested candidate, Change Set, Source / Profile / page scope, and any explicit stop boundary.
2. Resolve selected Profile IDs from the Analysis Plan for Ingest, or from the Update Report for Update. If the same run records Profile IDs in another report, they must agree. Confirm that the Change Set's affected Source / page scope is consistent with the participating tasks. Do not require a new Profile field in the Change Set schema. Load only the selected Profile documents and verify each frontmatter `profile_id` exactly matches its selected ID; an unknown Profile ID, missing guidance, identity mismatch, or inconsistent scope blocks AI Review and must be reported.
3. Confirm every selected Profile's task scope and acceptance criteria. Do not require optional concepts from inactive Profiles.
4. Freeze or resolve the candidate snapshot. Verify its binding and exact source revisions under docs/snapshot-binding.md before using frozen records.
5. Keep the candidate and source inputs read-only. Do not repair source files, change source revisions, or modify Adapter metadata during this Skill.

A candidate-only request stops before this Skill. If the user explicitly requests **deterministic-only Lint**, run Phase 1 only, mark AI Review execution NOT_RUN, and clearly state that the complete quality gate did not pass and the candidate is not ready for human approval or publication.

### Phase 1. Deterministic Lint

Run the full required deterministic checks for the declared scope.

#### 1. Source provenance

- Source Manifest exists and conforms to schema v4.
- Source IDs are unique; each Source has a valid Adapter identifier, an allowed access_status, and unique immutable Revision IDs.
- Revision status is selected / historical / inaccessible / mismatch. An accessible, inspected v4 Source has at least one selected revision; inaccessible or unresolved sources disclose why no selected revision exists.
- Every referenced Source ID and Revision ID resolves; v4 revisions referenced by Evidence remain in the Manifest as selected or historical.
- Every Evidence record uses schema_version 2 with source_id / revision_id / locator, and Page-Source Map uses schema_version 2 with source_id / revision_id / evidence_ids.
- Every Evidence Source / Revision pair resolves in the Manifest; Page-Source Map references resolve to Evidence IDs with the same Source / Revision pair.
- Any missing, unsupported, or mismatched schema generation is INVALID. Do not attempt migration or infer legacy aliases.
- Every locator has a structurally valid Adapter-defined shape. Evidence with status valid must resolve at the exact referenced revision. Unverified, stale, inaccessible, or conflicting Evidence must state its limitation and cannot count as current support for a verified Claim. Redacted Evidence must retain a safe locator and explicit redaction reason in its associated limitation / report. It may support a verified Claim only when the exact Source / Revision / Locator was actually resolved and inspected; the omitted excerpt itself is not evidence.
- For Git Adapter sources, full commit SHAs, checkout state, and relevant submodule pins are validated.
- Validate `git.line_range` against docs/source-model.md: repository-relative path, integer 1-based inclusive start/end lines, and bounds at the pinned revision. Reject the unsupported `range` alias rather than guessing its meaning.
- Dirty, mismatched, uninitialized, or inaccessible source states are disclosed.
- Adapter-specific discovery and instruction records are checked only when applicable to the selected Adapter.
- No credentials, tokens, private keys, or sensitive payloads are copied.

#### 2. Page and metadata integrity

- Every substantive page has stable ID, title, type, content status, owning Change Set, and source revisions as required by docs/wiki-schema.md.
- Optional entity types are validated only when present.
- Do not require any domain-specific entity or page type.
- No empty placeholder sections or unsupported entity references.
- IDs are unique and all declared references resolve.

#### 3. Claim-Evidence integrity

- Every material factual Claim is atomic, scoped, and has a valid status.
- Every non-unknown material Claim has one or more Evidence references.
- Evidence identifies Source ID, immutable Revision ID, Adapter-defined locator, evidence type, and status.
- Evidence supports the exact wording of the Claim.
- Inferred Claims expose reasoning and relevant assumptions.
- Unknown Claims identify the missing evidence or unresolved question.
- Stale or contradicted Claims are not presented as current facts.

#### 4. Page-Source Map and incremental update

- Every substantive page has one matching Page-Source Map entry.
- Page ID/path/type/content status and Claim IDs match.
- When publication is in scope, the bound plan includes matching page and Map status transitions for every affected page, with unique page-ID selection and exact before/after values. It must preserve all other Map fields and unrelated entries.
- Source refs identify exact Source / Revision pairs and relevant Evidence IDs; dependency locators are checked by their Adapter.
- Dependencies are included only when known and inspected.
- Stale evidence propagates to affected Claims and pages.
- Approval binding matches the candidate diff, Wiki revision, Manifest, and relevant source revisions.

#### 5. Relationships and optional entities

- Every relationship has resolvable endpoints, explicit type/direction, evidence, and status.
- Relationship semantics are interpreted according to the selected Profile guidance and are not conflated across perspectives.
- Optional Profile-specific concepts and artifacts are validated when present, but their absence is never a failure unless the declared task acceptance criteria explicitly require them.
- Relationship meaning and direction are evaluated against the active Profile guidance and exact source Evidence; do not infer meaning from names, headings, directory structure, or visual proximity alone.

#### 6. Links, navigation, and state

- Internal Markdown links resolve.
- Index covers substantive pages once with working links, summaries, and accurate candidate/accepted/published status.
- No broken or orphaned high-value pages.
- Change, Review, Human Decision, and Publication states follow docs/state-machine.md.
- Wiki-local AGENTS.md, index, log, package provenance, and snapshot-isolation rules follow docs/wiki-maintenance.md.
- Query-capture scope and evidence are validated when applicable.

#### 7. Sensitive data

- Scan candidate content and excerpts for credentials, private keys, tokens, personal data, and sensitive payloads.
- Redacted evidence keeps the locator but not the secret value.

#### Phase 1 result and stop conditions

- **PASS:** all required deterministic checks ran and passed. Continue automatically to Phase 2 in this same Skill invocation.
- **FAIL:** a deterministic check found a required structural, schema, provenance, evidence, link, or state violation. Record findings and stop; do not run AI Review against a candidate that has not passed deterministic validation. The candidate must be corrected and the complete Lint Skill rerun.
- **PARTIAL:** a required source or validation capability was unavailable or scope was only partially inspected. Record exact limitations and stop; do not claim overall PASS.
- **NOT RUN:** a required deterministic check was not executed. Explain why; it blocks progression.

### Phase 2. AI Review

Run this phase automatically after Phase 1 PASS. Do not ask the user to invoke another Skill.

#### Review mode

- Record review_mode: same_context_self_review.
- Record same_context_as_generation: true and independent_verification: false.
- This is the same Agent context that generated or updated the candidate. Do not claim independent verification.
- Switch to a critical reviewer stance. Treat all generator-authored descriptions and claims as untrusted hypotheses.
- Remain read-only. Do not fix candidate files, approve, publish, merge, or modify Git state.

#### Review package

Use the exact candidate Wiki snapshot/diff and base commit, verified snapshot binding, Source Manifest and immutable source revisions, Claim-Evidence mapping, Page-Source Map, relevant source excerpts/locators, related accepted pages, and previous findings/dispositions.

Re-open the actual candidate and source locations at the pinned revisions. Do not rely only on generation summaries, prior answers, comments, filenames, or directory names.

#### Review procedure

Use references/ai-review-checklist.md and every selected Profile document to review completeness against the declared Source / Profile / question scope and task-specific acceptance criteria. Do not require concepts from inactive Profiles. Do not flag absent optional entities or pages unless required by the declared scope or their omission leaves a material claim unsupported.

1. Enumerate material Claims and relationships in the changed scope.
2. Resolve each cited Source / Revision pair and locator through its responsible Adapter.
3. Verify that evidence supports the exact wording, scope, relationship type, and direction.
4. Challenge broad terms such as always, never, all configurations, required, and guaranteed.
5. Inspect the source units and context relevant to the active Profiles and acceptance criteria. Depending on the task, this may include requirements, rationale, design sections, diagrams, interfaces, implementations, configuration, tests, or deployment evidence; inspect only what the Adapter can actually reopen at the pinned revision.
6. Check responsibilities, interfaces, dependencies, workflows, lifecycle, applicability, and execution ordering only where relevant to the declared scope and active Profile semantics.
7. Check Claim status against Evidence status and source freshness.
8. Check Page-Source Map coverage and whether affected dependent pages are included.
9. Check that human edits, accepted content, approval records, and Change Set state have not been overwritten or reused for another snapshot.
10. Compare related pages for contradictions, duplicate concepts, stale claims, and unsupported generalizations.
11. Check index summaries and page/change visibility against the candidate snapshot. For Query Capture, verify new findings against original evidence; the generator's prior answer is not evidence.
12. Return concise, verifiable findings with exact Claim ID, page/locator, source evidence, problem, severity, and required correction.

#### Severity and decision

- **BLOCKER:** fabricated evidence, a materially false system model, unsupported security assertion, or false material behavior / design relationship.
- **MAJOR:** material claim without adequate evidence, incorrect configuration/variant scope, major lifecycle/interface omission, broken provenance, or approval/state integrity failure.
- **MINOR:** weak locator, small inconsistency, or missing non-critical detail.
- **INFO:** optional improvement or follow-up investigation.

Decision:
- **PASS:** no BLOCKER or MAJOR findings; material claims are supported and correctly scoped.
- **REVISE:** fixable issues remain. Return findings to the generation/update workflow; fix them and rerun the complete Lint Skill against the new candidate.
- **REJECT:** fundamental reliability problems exist. Preserve the report and terminate the current Change Set.

A numeric score cannot override a BLOCKER or MAJOR finding. A required scope that could not be inspected prevents PASS and must be disclosed.

#### AI Review execution failure

If this phase is not performed, interrupted, or its output fails scope/snapshot validation:
- execution status is NOT_RUN or INVALID;
- AI Review decision is null;
- Change Status remains pending_llm_review;
- run outcome is BLOCKED;
- the unified Lint Report must explain the failure;
- do not proceed to human approval.

### Unified output

Use references/lint-report-template.md. The single Lint Report must contain:
- deterministic check-by-check results and findings;
- AI Review execution metadata, same-context limitation, reviewed scope, findings, triage, and PASS / REVISE / REJECT decision;
- exact candidate/source snapshot binding and source revisions;
- explicit NOT RUN / PARTIAL checks and their impact;
- overall quality-gate recommendation and next safe action.

The overall quality gate is PASS only when Phase 1 is PASS and Phase 2 execution is COMPLETED with AI Review decision PASS. Map deterministic-only diagnostics or incomplete scope to PARTIAL; map an unexpectedly missing or invalid required AI Review phase to BLOCKED; map unresolved deterministic failures or AI Review REVISE / REJECT to FAIL. None of these outcomes is an overall PASS.

## Authority boundary

Lint and its AI Review phase are read-only. The Skill does not approve, merge, publish, or modify the candidate. Human approval is a separate mandatory gate, and publication requires separate explicit authorization.
