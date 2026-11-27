---
name: code-wiki-integrate
description: Synthesize knowledge across repositories or components when a higher-level architecture view is useful.
---

# code-wiki-integrate

## Goal

Answer a cross-repository or higher-level architecture question using existing Wiki knowledge and targeted source verification. This is optional; a single repository Wiki does not need an Integrate stage.

## Normative references

Follow docs/skill-contracts.md, docs/independent-review-execution.md, docs/wiki-schema.md, docs/question-driven-extraction.md, docs/claim-evidence-model.md, docs/state-machine.md, docs/failure-handling.md, and docs/language-policy.md. Derive the structure of any optional page from the synthesis question and available evidence; no dedicated entity template is required.

## Preconditions

- Source Manifest pins the relevant repositories.
- Relevant repository pages, Claims/Evidence, Page-Source Map, and source revisions are available.
- Candidate/accepted/stale status is clear.
- The user question or identified need actually requires synthesis across repository/component boundaries.

If these conditions are not met, produce a bounded gap report. Do not manufacture a higher-level architecture model to satisfy this Skill.

## Procedure

1. Define the exact synthesis question and the repositories/components in scope.
2. Read the relevant Wiki pages, Claims, Evidence, Page-Source Map, and pinned source revisions.
3. Preserve candidate, partial, stale, contradicted, and unknown states.
4. Re-read only source ranges needed to validate a cross-boundary claim, interface, dependency, or contradiction.
5. Create a relationship only when endpoints, semantics, direction, and evidence are clear. Distinguish build dependencies from runtime communication and other behavior.
6. Create a higher-level architecture page only when it provides durable value. Optional entity types are not prerequisites.
7. Verify both sides of an interface where possible. Record unresolved endpoints and assumptions explicitly.
8. Update Claims/Evidence and Page-Source Map for the pages and sources actually inspected.
9. Synchronize index and contextual links, record the integration report and observed event, then return a candidate diff to the orchestrator.
10. Apply the requested execution boundary. Lint, independent Review, human approval, and publication follow the common workflow; this Skill does not self-approve or publish.

## Outputs

- Optional higher-level architecture page.
- Evidence-backed cross-repository/component relationships, only when relevant.
- Updated Claims/Evidence and Page-Source Map entries.
- Integration report with scope, verified findings, conflicts, unknowns, and limitations.
- Proposed Wiki diff.

## Failure behavior

Report inaccessible repositories, one-sided interfaces, conflicting evidence, and unverified relationships. Continue only independent scopes. Never infer a complete system architecture from partial source evidence.

## Critical rule

A build graph proves only the build relationship it represents. It does not by itself prove runtime calls, communication, ownership, or execution order.
