---
name: code-wiki-query
description: Answer engineering questions from the accepted Code LLM Wiki with source citations and uncertainty; route explicitly requested answer writeback to a reviewed candidate update.
---

# code-wiki-query

## Goal

Answer engineering questions by combining accepted Wiki knowledge with direct, bounded inspection of the pinned source code whenever needed. Do not silently turn incomplete, stale, or unreviewed content into certainty.

## Normative references

Follow docs/skill-contracts.md, docs/knowledge-profiles.md, docs/wiki-schema.md, docs/question-driven-extraction.md, docs/claim-evidence-model.md, docs/state-machine.md, and docs/language-policy.md. Load `profiles/code.md` as the active Profile.

Follow docs/wiki-maintenance.md for index-first navigation, optional query logging, and requested knowledge capture.

## Inputs

- User's engineering question and the accepted Wiki snapshot / index.
- Relevant Source / Code Profile scope and source references.
- Optional pinned Git Adapter checkout with full commit SHA when bounded read-only source inspection is needed because Wiki knowledge is insufficient. The current executable Code Query supports Git Sources only.

## Active Profile boundary

This Skill answers through the Code Knowledge Profile (`code`) only. Use it for questions about observed software behavior and implementation. If a question requires Spec / Design interpretation or cross-Profile synthesis, state that the corresponding Profile route is not currently executable; do not silently treat Code Profile findings as a complete answer to the design question.

## Default trust policy

- Query pages with `content_status: accepted` whose owning Change Set is `published` by default.
- Exclude draft, pending, rejected, superseded, stale, and contradicted claims from unqualified factual answers.
- Do not treat a verified Claim as proof that its page/change is approved; check page/change publication status separately.
- If the user explicitly asks to inspect candidate or historical content, label its state and revision clearly.
- Distinguish verified facts, inferences, unknowns, and conflicts.
- Require Manifest v4 and Page-Source Map v2, and validate every existing Evidence record as schema v2 before querying. An empty Evidence collection is valid and provides no recorded Evidence. Read Source / Revision / Adapter Locator fields only. If a required artifact is missing or any existing record uses an unsupported or mismatched schema version, report INVALID and do not use the affected records as accepted evidence. Do not fall back to old field aliases, migrate, or rewrite records.
- Derive a task-specific extraction contract from the question when multiple fields or relationships are needed. Do not require or invent a global schema extension for a one-off question.
- For every published change, verify its completed receipt, binding, and observed finalization commit under docs/publication-recovery.md before exposing its new knowledge. Accepted/published labels alone cannot bypass a missing, incomplete, or corrupt receipt.

## Procedure

1. Read the destination Wiki's AGENTS.md and wiki/index.md at the selected accepted snapshot. Use the index to locate relevant knowledge, then classify the question by the concepts actually present in the repository; do not force it into a predefined entity taxonomy. If the index is missing or incomplete, use scoped page discovery and disclose the navigation gap without editing it.
2. Identify relevant Source IDs / revisions, pages, and concepts defined by `profiles/code.md`.
3. Read the relevant published Wiki pages, Claim-Evidence records, and source references.
4. Check page/change publication status, Claim status, Evidence status, and source revision freshness.
5. Determine whether the Wiki evidence is sufficient for the actual question. If not, inspect the pinned source directly using the source-unit discovery, read-depth, and interpretation guidance in `profiles/code.md`. Follow only the code paths needed to verify the answer; no separate Code Analysis Skill or precomputed code index is required.
6. Answer with applicable scope and distinguish facts from inference.
7. Cite Source ID, immutable Revision ID, and Adapter-defined locator for material claims. For Git Sources, include repository, full commit, path, and line / symbol / configuration locator.
8. If Wiki and source evidence are insufficient or unavailable, say exactly what is unknown and identify the additional source or configuration that must be inspected.
9. If sources conflict, disclose the conflict; do not choose a side without a documented resolution.
10. Keep ordinary queries read-only, including Wiki files and the log. Read-only source inspection is allowed; it does not authorize writing pages, index, Claims, maps, or schema changes. Append a redacted query event only when an explicit request or existing local query_logging policy authorizes log-only writes; a strict read-only request overrides that policy.
11. If the user requests saving useful findings, use the query-capture mode in skills/code-wiki-update/SKILL.md and references/query-capture-template.md. Preserve the request's scope and existing authorization. Capture is a separate candidate write with ordinary quality gates, not immediate acceptance of this answer. Without a save request, suggest a concrete knowledge gap only when useful and create no capture file.

## Output format

- Direct answer.
- Relevant Source scope and active Profile: `code`.
- Verified evidence and source locators.
- Inferences and assumptions.
- Constraints, exceptions, conflicts, and unknowns.
- Optional follow-up investigation.
- Query log event reference only if persisted, or an explicit not-persisted status when a requested event could not be saved.
- If capture was requested, candidate Change ID, affected pages, and actual gate status; keep the direct answer distinct from the writeback result.

Do not cite a Wiki summary as if it were the original source. Preserve underlying source provenance.
