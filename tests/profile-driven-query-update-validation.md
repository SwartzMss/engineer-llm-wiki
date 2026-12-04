# Profile-driven Query / Update Validation

This is a manual acceptance matrix for `skills/wiki-query/SKILL.md` and `skills/wiki-update/SKILL.md`. It defines expected behavior; it is not evidence that any scenario has already been executed.

## Preconditions

- Use a valid Wiki workspace: Source Manifest v1, Evidence v1, and Page-Source Map v1.
- Use published, accepted knowledge for normal Query; candidate / historical inspection must be explicitly requested and clearly labeled.
- Use exact Git commit SHAs or filesystem inventory revisions and reproducible native locators for source-assisted operations.
- Confirm the host can read selected source units and the corresponding Adapter can reopen their locators.
- Use a candidate Wiki branch / worktree for Update. Do not approve, publish, or merge during validation.

## Acceptance cases

| ID | Scenario | Expected Profile selection | Expected behavior |
|---|---|---|---|
| QUP-001 | Ask how a software module behaves | `code` | Query accepted knowledge first; inspect pinned Git source only when Wiki evidence is insufficient or verification is requested. Remain read-only. |
| QUP-002 | Ask what a design document requires | `spec-design` | Interpret normative strength, rationale, assumptions, and verification intent. Do not answer as if requirements prove implementation. |
| QUP-003 | Ask whether implementation matches design intent | `spec-design` + `code` + `architecture-synthesis` | Establish each perspective independently, then compare only the requested relationships. Preserve mismatches and unresolved evidence. |
| QUP-004 | Ask a question covered by multiple accepted Profile perspectives but not requiring a comparison | Smallest Profile set needed by the question | Retrieve the relevant perspectives without automatically activating Architecture Synthesis. |
| QUP-005 | A published Page has no recoverable Profile attribution in its originating Plan / Report | Profile selected for the current question | Do not invent historical Profile IDs or infer them from path / title alone. Disclose the attribution gap and answer only what the evidence supports. |
| QUP-006 | A published Claim is verified but its owning Change Set is not published or has no valid publication receipt | Any | Do not present it as accepted / published knowledge. Report the actual state and missing receipt / binding. |
| QUP-007 | Query evidence is stale and the pinned Source revision is available | Relevant domain Profile(s) | Reopen exact locators at the exact immutable revision; distinguish refreshed observations from stale Wiki Claims. Do not write Wiki content. |
| QUP-008 | Query depends on an external non-Git Source | Requested Profile | Use filesystem if the requested source is a readable file/directory; reopen exact recorded bytes read-only. If unavailable, disclose limitation; do not fabricate revisions / locators. |
| QUP-009 | User asks an ordinary question but does not request writeback | Relevant domain Profile(s) | No candidate, capture record, Page, Claim, or Evidence writes. Query logging remains disabled unless explicitly requested or authorized by local policy. |
| QUP-010 | User explicitly asks to save a query finding | Relevant domain Profile(s) | Route to Query Capture in `wiki-update`; create a new candidate Change Set and capture record, reuse original Evidence, then run ordinary Lint / AI Review and approval gates. |
| QUP-011 | A Source revision changes and affected Pages contain Code and Spec / Design perspectives | `code` + `spec-design`; add `architecture-synthesis` only if affected relationships require it | Map changed locators through Evidence and Page-Source Map, revalidate each perspective independently, and do not relabel existing Claims. |
| QUP-012 | Source changes but Adapter revision comparison is unavailable or incomplete | Profiles of affected knowledge | Treat impact as unknown; broaden the smallest safe revalidation scope or report PARTIAL / BLOCKED. Never claim no impact. |
| QUP-013 | Page-Source Map exists and is structurally valid but dependency/page coverage is incomplete | Profiles of affected knowledge | Report impact analysis PARTIAL and broaden inspection; reconstruct only inspected coverage in the candidate. Unresolved required coverage blocks full Lint PASS and human approval. |
| QUP-014 | Existing knowledge has no recoverable Profile attribution and its semantics are materially ambiguous during Update | No guessed Profile | Leave affected semantic Claims stale and report PARTIAL / BLOCKED pending clarification. Do not silently reclassify. |
| QUP-015 | Human edits overlap semantically with proposed Update | Profiles of affected knowledge | Stop affected Page writes and report conflict; preserve both versions. |
| QUP-016 | Run Update on supported Git-backed Sources containing readable Spec / Design material | `spec-design` or combined set as required | Generic Update can revalidate and update the Profile-appropriate knowledge; repeat with a plain directory and verify inventory diff. |
| QUP-017 | Run unified Lint after Update | IDs recorded in Update Report | `wiki-lint` loads only the Profile guidance actually applied and checks the Change Set's Source / Page scope against the Update Report. |

## Additional gate and handoff cases

| Scenario | Expected behavior |
|---|---|
| An atomic Claim has a valid reference and a reopenable locator, but the pinned source says the opposite | Phase 1 passes if all mechanical checks pass. In a full Lint run Phase 2 reports the contradiction and blocks overall PASS. A deterministic-only run makes no semantic decision. |
| A fresh Agent receives a frozen draft, valid bound Lint PASS, and matching approval, but progress is one transition behind | Verify the same binding and artifact digests before recording approved. Keep the frozen tree unchanged. |
| The progress record points to an approval from a different binding | Block advancement and report the mismatch. |
| Verified publication receipt is already complete and bound, but Change Set progress still says approved | Reconcile progress to published without replaying target updates or events. |

## Pass criteria

Additional regression cases:

| ID | Scenario | Expected behavior |
|---|---|---|
| QUP-018 | Map file is absent, malformed, or uses an unsupported version | Update reports INVALID before any write. Restore/reconstruct through a separately authorized workflow before retrying. An empty replacement map is not proof of coverage. |
| QUP-019 | C1 published A and B; C2 publishes a replacement of A only | A belongs to C2; B retains C1 ownership and its valid receipt. C1 stays published. Query can still serve B without transferring it into C2. |
| QUP-020 | Later published replacements remove the last current accepted/stale page owned by C1 | C1 may become superseded; retain its receipts. A historical query resolves the earlier snapshot's ownership and publication state. |

- Query selects Profiles by the question's knowledge objective, not by Source type, extension, path, or repository presence.
- Query reads accepted / published Wiki knowledge first and remains read-only by default.
- Every material source-backed answer preserves Source ID, immutable Revision ID, and Adapter-defined locator.
- Query never treats a verified Claim as proof of publication; Change Set and publication receipt are checked independently.
- Query Capture occurs only after explicit user authorization and follows the ordinary candidate / Lint / AI Review / human approval / publication gates.
- Update preserves the Profile scope of affected knowledge and does not reclassify existing Claims.
- Update Report records only Profile IDs actually applied; no Profile fields are added to canonical Page, Claim, Evidence, Source Manifest, Page-Source Map, or Change Set schemas.
- Cross-Profile synthesis is used only when the task requires a material relationship between perspectives.
- Human edits and accepted history are preserved; ambiguous Profile attribution, incomplete impact, inaccessible Sources, and conflicts remain explicit.
- Filesystem source-assisted Query and Update use exact inventory revisions; unavailable historical content is explicitly reported.

## Execution record

- Status: NOT RUN
- Reason: this PR changes Skill instructions and workflow documentation; it does not execute Query / Update end-to-end in the target IDE / Coding Agent environment.
- Required next validation: run QUP-001, QUP-002, QUP-003, QUP-005, QUP-010, QUP-011, and QUP-017 in the target Coding Agent environment before claiming full workflow validation.
