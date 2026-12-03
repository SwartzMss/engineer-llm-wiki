# Source / Profile-driven Ingest Validation

This is a manual acceptance matrix for `skills/wiki-init/SKILL.md`, `skills/wiki-ingest/SKILL.md`, and `skills/wiki-lint/SKILL.md`. It defines expected behavior; it is not evidence that the scenarios have already been executed.

## Preconditions

- Use a valid Wiki workspace: Source Manifest v4, Evidence v2, Page-Source Map v2.
- Use exact immutable Git commit SHAs and a clean tracked worktree for each Git Source; use SHA-256 inventory revisions for filesystem sources.
- Confirm the host can read the selected source units and the corresponding Adapter can create and reopen their locators.
- Use a candidate Wiki branch / worktree; do not approve, publish, or merge during validation.

## Acceptance cases

| ID | Scenario | Expected Profile selection | Expected behavior |
|---|---|---|---|
| SPI-001 | General understanding of one software repository | `code` | One bounded repository-understanding task by default; explain purpose, boundaries, entry points, and main paths without exhaustive symbol / file inventories. |
| SPI-002 | Understand requirements and design intent in documents tracked by a Git Source | `spec-design` | Apply normative-strength and design interpretation rules. Do not generate a Code repository overview merely because the source is a Git repository. |
| SPI-003 | Compare a design description with its implementation | `spec-design` + `code` + `architecture-synthesis` | Preserve design and implementation Claims separately, verify each against its own Evidence, then synthesize only the requested relationships and conflicts. |
| SPI-004 | Compare two Git Sources for a shared boundary or contract | Relevant domain Profile(s) + `architecture-synthesis` | One bounded task may name both Sources; verify both sides where possible. Do not create a task per Source by default. |
| SPI-005 | One Source contains both code and design material, and the task asks for both perspectives | `code` + `spec-design`; add `architecture-synthesis` only if comparison is material | Keep the two perspectives separate even though they share one Source ID and Revision ID. |
| SPI-006 | User asks for a design Profile over an external non-Git source | `spec-design` | Use filesystem Adapter without Git; establish inventory and exact locator, or report PARTIAL / BLOCKED for unavailable formats. Do not substitute Code Profile or fabricate evidence. |
| SPI-007 | A Git-backed source contains an unreadable binary, embedded asset, or unsupported structure | Requested Profile | Mark only the affected source units PARTIAL / inaccessible; do not imply complete extraction or invent structural locators. |
| SPI-008 | Git Source revision does not match the Manifest or tracked worktree is dirty | Requested Profile | Stop evidence analysis for that Source until an exact, safe revision is established. |
| SPI-009 | Several Sources and Profiles jointly answer one objective | Smallest relevant Profile set | Analysis Plan tasks are objective-driven, not one task per Source, Profile, file, or entity. |
| SPI-010 | Lint a candidate produced by generic Ingest | IDs from Analysis Plan | `wiki-lint` loads only the selected Profile guidance, checks the Change Set Source / page scope against the Analysis Plan, and reviews only the declared task scope. |
| SPI-011 | Initialize a Git Source that contains both implementation and design material | No Profile is selected during Init | `wiki-init` records the Source identity, immutable revision, access state, and navigation hints only. It does not create domain Claims or select a Knowledge Profile; Ingest selects Profiles from the later knowledge objective. |
| SPI-012 | Lint a valid Ingest candidate with a bound Analysis Plan | IDs from the bound Plan | The Plan exists at `wiki/_meta/changes/<change-id>/analysis-plan.md`; Change Set, Binding, Plan frontmatter, Binding file entry, Plan digest, Source / Revision scope, and `plan_id` agree. Lint verifies and reconstructs the candidate before reading any Profile ID from the Plan. |
| SPI-013 | Ingest candidate has a missing, wrong-path, mismatched-ID, or digest-mismatched Plan reference | None; Profile loading must not occur | Mark the run BLOCKED and AI Review NOT_RUN. Do not search another path, use a previous Plan, infer Profile IDs, or fall back to conversation history. |
| SPI-014 | Analysis Plan bytes change after the candidate is frozen | None until a new candidate is bound | Candidate tree / patch / Plan digest mismatch blocks Lint. Do not refresh the expected digest in place or reuse prior Lint / approval results; create a new candidate and Binding. |
| SPI-015 | A non-Ingest Change Set contains an Analysis Plan reference, or an Ingest Change Set omits it | None | Reject the inconsistent origin / Plan contract before Phase 1; non-Ingest `analysis_plan_ref` and Binding `analysis_plan` must be null. |

## Pass criteria

- Profile selection follows the knowledge objective, not Source type or file extension.
- Every material Claim retains exact Source ID, immutable Revision ID, and Adapter-defined locator.
- Design intent, observed implementation, and test results remain distinct.
- Architecture Synthesis is not activated merely because multiple files or Sources exist; it is used only for a material cross-perspective / cross-boundary question.
- Ingest and Lint do not introduce Profile fields into Source Manifest, Evidence, Page-Source Map, or the shared Claim envelope.
- Unsupported Source / Profile capabilities and uninspected units remain explicit.
- All candidates still require deterministic Lint, AI Review, human approval, and explicit publication authorization.
- Ingest Profile scope is read only from the exact Analysis Plan included in and verified against the frozen candidate Binding.

## Execution record

- Status: NOT RUN
- Reason: this PR changes Skill instructions and workflow documentation; it does not execute an IDE / Coding Agent end-to-end run.
- Required next validation: run SPI-001, SPI-002, SPI-003, SPI-006, SPI-010, SPI-011, and SPI-012 through SPI-015 in the target Coding Agent environment before claiming full workflow validation.
