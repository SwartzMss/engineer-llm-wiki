# Strict Quality Gate

## 1. Approval policy

No generated Wiki content becomes accepted knowledge until it passes:
1. the unified wiki-lint quality gate, which runs deterministic checks followed by same-context AI Review;
2. human Review and approval of the exact candidate snapshot;
3. explicit publication authorization/action.

A high aggregate score cannot override a critical factual error or missing evidence. An AI Review PASS is not human approval. Approval is not publication.

## 2. Separate state domains

Do not mix Claim status, Evidence status, Change status, AI Review decision, Human decision, and Publication status. Their canonical values and transitions are defined in docs/state-machine.md.

## 3. Gate states

- PASS: no BLOCKER or MAJOR findings; evidence and scope are adequate; ready for human review.
- REVISE: fixable factual, evidence, completeness, or consistency problems remain.
- REJECT: fundamental unsupported architecture, fabricated evidence, or repeated/critical inaccuracies make the candidate unsuitable.

PASS is not the same as approved or published. A required check that did not run is NOT RUN and blocks progression; it must never be reported as PASS.

## 4. Review dimensions

| Dimension | Suggested weight |
|---|---:|
| Factual correctness | 30% |
| Evidence traceability | 25% |
| Completeness | 20% |
| Cross-page consistency | 15% |
| Clarity | 10% |

A critical finding in factual correctness or evidence traceability blocks PASS regardless of score. Completeness is evaluated against the declared Source / Profile / task scope and acceptance criteria—not against every optional entity type or template heading.

## 5. Unified Lint gate

The user-facing Lint gate is one invocation of wiki-lint. It contains two ordered internal phases: deterministic structural/provenance checks and AI Review. It checks:
- required files, metadata, stable IDs, and schema;
- Source Manifest and exact immutable revisions;
- Source identity, revisions, and declared scope;
- Claim-Evidence references and locator resolution where the host can verify;
- Page-Source Map coverage and dependencies;
- internal links and relationship types;
- stale, contradictory, or overgeneralized claims;
- sensitive-data leakage;
- Wiki-local maintenance instructions, index coverage/status, contextual links, append-only log integrity, and query-capture provenance under docs/wiki-maintenance.md. Administrative files do not need fabricated Claims.

Deterministic Lint result is PASS / FAIL / PARTIAL. Every deterministic check is PASS / FAIL / PARTIAL / NOT RUN with scope and reason. After deterministic PASS, the same Skill invocation automatically performs AI Review. The unified quality gate is PASS only when deterministic checks pass and AI Review completes with decision PASS. There is no mandatory entity inventory or per-entity page coverage gate. Required NOT RUN checks block progression.

Before any gate that relies on a frozen snapshot, validate the binding under docs/snapshot-binding.md. A required corrupt/missing binding blocks advancement rather than being accepted as an alternative snapshot. Publication and retry additionally require docs/publication-recovery.md; labels alone do not establish completion.

## 6. AI Review phase inside Lint

After deterministic Lint PASS, wiki-lint MUST perform AI Review automatically in the current Agent context. The Agent must re-open the candidate and pinned source evidence rather than relying on generation conclusions.

No Subagent or second conversation is required. This is same-context self-review, not independent verification; the unified Lint Report must disclose this limitation. If the phase is not performed or its result is invalid, record execution as NOT_RUN / INVALID and do not proceed to human approval.

The current Agent must:
- receive exact source revisions, relevant source excerpts, candidate pages, Claim-Evidence mapping, Page-Source Map, and prior findings;
- enumerate material claims and verify evidence fit;
- check Source / Profile scope, relevant domain boundaries, interface direction, relationship types, lifecycle, failure paths, security, and deployment where applicable;
- challenge broad terms such as always, never, all platforms, required, and guaranteed;
- report exact claim, evidence, problem, severity, and correction.

The current Agent performs the review itself. It must re-open the exact candidate and source snapshots, bind the unified Lint Report to those revisions, and state that the review shares context with generation. See docs/ai-review-execution.md and references/ai-review-checklist.md.

## 7. Severity

- BLOCKER: fabricated source/revision, material false architecture claim, unsafe security claim, or unsupported runtime relationship.
- MAJOR: important claim lacks evidence, wrong configuration scope, a significant lifecycle/interface omission relative to the declared question and task acceptance criteria, or build/runtime confusion.
- MINOR: incomplete detail, weak locator, small inconsistency, or unclear wording.
- INFO: optional improvement or follow-up investigation.

BLOCKER or MAJOR findings prohibit PASS. A waiver cannot override fabricated evidence, BLOCKER, or a mandatory check that did not run.

## 8. Risk-based escalation and batch review

Follow docs/human-escalation-policy.md.

- Human-in-the-loop is for material engineering decisions and governance, not manual validation of every generated record.
- Deterministic checks validate repeatable facts; the Generation Skill resolves fixable findings; the AI Review pass challenges material semantic claims.
- Do not request per-page, per-Claim, per-source-unit, or per-relationship confirmation.
- A valid Unknown / unresolved item is not automatically blocking. Escalate only when it affects a declared acceptance criterion or a material ownership, lifecycle, interface, security, concurrency, or historical decision.
- Consolidate genuine questions in one Human Review Summary. Human approval is one decision for the exact immutable Change Set, not a series of item-level approvals.
- The human reviewer has access to the full diff and evidence package, but should focus detailed inspection on escalated/high-impact items and rely on passed gates for routine mechanical checks.
- No unresolved BLOCKER/MAJOR finding may remain at human approval. Non-blocking Unknowns may be accepted only as explicitly disclosed limitations; they are never relabeled verified.

## 9. Human approval

Human decisions are approve / request_changes / reject. Prepare the review package with references/human-review-summary-template.md before presenting it to the human reviewer.

The human reviewer must inspect the exact Wiki Diff and changed-page scope, the Source Manifest and relevant source revisions, the unified Lint Report (including its deterministic and AI Review sections), the consolidated human-decision items, and disclosed limitations/waivers. The complete Claim-Evidence and source records must be available for drill-down. The reviewer is not expected to manually re-validate every routine source locator, source unit, or relation that passed deterministic checks and AI Review.

Approval MUST bind to the candidate Wiki commit or diff digest, base commit, changed page scope, Source Manifest version/digest, relevant source revisions, and the unified Lint Report ID/digest. Any material change invalidates approval. Full rules and the decision record are in docs/human-review.md and references/human-decision-template.md.

## 10. Publication

Only the human may authorize publication/merge. The publication record links the resulting Wiki commit to the approval decision. Do not push, merge, or publish without explicit authorization. If a published change is wrong, create a corrective change or revert commit; do not rewrite published history.

## 11. Required reports

Each run stores the appropriate Init Report, Ingest Analysis Plan, or Update Report, one unified Lint Report containing deterministic and AI Review results, and the human decision record when those gates apply. The Analysis Plan is the Ingest task registry, run summary, and continuation record; do not create a separate Ingestion Report. Cross-source synthesis is recorded within the relevant Ingest tasks and Analysis Plan. Reports include exact source revisions, scope, checks not run, limitations, findings, and recovery actions.

The orchestrator records the observed Lint event under docs/wiki-maintenance.md. Lint remains read-only, and reports/events produced after candidate freeze must not alter the reviewed snapshot. Their persistence location or deferred status is reported explicitly.

Templates:
- references/init-report-template.md
- references/update-report-template.md
- references/lint-report-template.md
- references/analysis-plan-template.md
- references/human-review-summary-template.md
- references/human-decision-template.md
