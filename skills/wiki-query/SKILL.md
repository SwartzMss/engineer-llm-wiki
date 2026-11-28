---
name: wiki-query
description: Answer engineering questions from accepted Engineering Wiki knowledge and bounded source inspection using the smallest applicable Knowledge Profile set.
---

# wiki-query

## Goal

Answer the user's engineering question from accepted, published Wiki knowledge first, then perform bounded read-only source inspection when the Wiki is insufficient or the user explicitly requests verification. Apply the smallest Knowledge Profile set required by the question. Preserve source provenance, uncertainty, conflicts, and publication state.

## Normative references

Follow:

- `docs/skill-contracts.md`
- `docs/knowledge-profiles.md`
- `docs/source-model.md`
- `docs/wiki-schema.md`
- `docs/question-driven-extraction.md`
- `docs/claim-evidence-model.md`
- `docs/state-machine.md`
- `docs/language-policy.md`
- `docs/wiki-maintenance.md`
- `docs/publication-recovery.md`

Load only the selected Profile guidance from `profiles/`. Do not load unrelated Profiles.

## Inputs

- The user's question and any explicit scope / comparison constraints.
- The accepted Wiki snapshot, `AGENTS.md`, `wiki/index.md`, Source Manifest, Page-Source Map, Claims, Evidence, and owning Change Sets / reports as relevant.
- Optional access to the exact pinned Source revisions through their responsible Adapters when Wiki evidence is insufficient or source verification is requested.
- Access to `docs/knowledge-profiles.md` and `profiles/` to select and load the appropriate Profile guidance.

The current executable Source Adapter is Git. Do not imply that external non-Git Sources or unreadable Git-tracked assets can be inspected.

## Profile selection

1. Interpret the knowledge objective: what kind of answer would actually resolve the question?
2. Select the smallest Profile set from `docs/knowledge-profiles.md`, based on the knowledge objective rather than Source type, file extension, page path, or repository presence.
3. Typical routing:
   - Observed software behavior, implementation, module responsibility, execution path, or code-level cause: `code`.
   - Requirements, intended behavior, design rationale, constraints, assumptions, or verification intent: `spec-design`.
   - A material comparison across design intent, implementation, tests, or Source boundaries: the relevant domain Profile(s) plus `architecture-synthesis`.
4. Treat `architecture-synthesis` as an additional synthesis lens, not a standalone domain Profile. Use it only when the answer must relate at least two distinct Source boundaries or knowledge perspectives.
5. Load each selected Profile and verify its frontmatter `profile_id` exactly matches the selected ID.
6. If the question spans multiple perspectives, keep each perspective distinct until the relationship is evidenced. Do not silently substitute Code Profile reasoning for a Spec / Design question.
7. If the requested Profile or Source capability is unavailable, answer only the supported portion and state the exact limitation. Ask one focused clarification only when the knowledge objective itself is materially ambiguous.

Profile IDs are query execution scope, not new fields on Pages, Claims, Evidence, the Source Manifest, or Page-Source Map. Where an originating Analysis Plan or Update Report records Profile IDs, use it as provenance context; do not require a new Profile field in the canonical schema. If historical Profile attribution is unavailable, do not invent it. Select the lens needed for the current question and disclose any material attribution gap.

## Preconditions and trust policy

- Require Source Manifest v4 and Page-Source Map v2, and validate every existing Evidence record as schema v2 before relying on it. An empty Evidence collection is valid. A missing required artifact or unsupported / mismatched record is INVALID; identify it and do not guess, repair, migrate, or fall back to an older schema.
- Query Pages with `content_status: accepted` whose owning Change Set is `published` by default.
- A partial replacement does not supersede the entire owning Change Set: unchanged pages retain their original owner and receipt. Resolve ownership at the selected Wiki snapshot, not from the newest change affecting another page in the batch.
- Exclude draft, pending, rejected, superseded, stale, and contradicted Claims from unqualified factual answers.
- A verified Claim is not proof that its Page or Change Set is approved / published. Check page, Change Set, and publication state separately.
- For every published change used, verify its completed receipt, binding, and observed finalization commit under `docs/publication-recovery.md`. Accepted / published labels alone cannot bypass a missing, incomplete, or corrupt receipt.
- If the user explicitly asks for candidate or historical knowledge, label its state, owning Change Set, and revision. Never present it as accepted knowledge.
- Derive a task-specific extraction contract only when the question requires multiple fields, a structured comparison, or relationship tracing. Do not add a global schema field for a one-off query.

## Procedure

### 1. Establish the accepted Wiki snapshot

1. Read the destination Wiki's `AGENTS.md` and `wiki/index.md` at the selected accepted snapshot.
2. Use the index for navigation. If it is missing or incomplete, perform scoped page discovery and disclose the navigation gap; do not repair files during Query.
3. Validate the canonical Source Manifest, Page-Source Map, Evidence records, and any relevant Claim / Change Set / report records.
4. Resolve each relevant Page's owning Change Set and publication state. Verify publication receipts before exposing the corresponding new knowledge.
5. Do not infer approval, publication, or Profile identity from a title, filename, path, directory, or index summary alone.

### 2. Select and load Profiles

1. Select the smallest Profile set for the user's question using the routing rules above.
2. Load only those Profile documents and verify their IDs.
3. Identify relevant accepted Wiki pages and Claims using the index, their actual content, their evidence, and their owning change records.
4. Use originating Analysis Plans / Update Reports as useful Profile provenance when available. A page path or page type is only a navigation hint, not proof of its Profile.
5. If accepted knowledge contains multiple perspectives, preserve their distinct Claim statements and evidence. Add `architecture-synthesis` only when the question asks for a material relationship between them.

### 3. Retrieve and assess Wiki evidence

1. Read the smallest relevant published Pages, Claims, Evidence records, and Page-Source Map entries.
2. Check Claim status, Evidence status, Source / Revision validity, page content status, owning Change Set state, and publication receipt.
3. Check whether Evidence still refers to the exact Source Revision and whether a newer selected revision makes the knowledge potentially stale.
4. Distinguish:
   - supported facts;
   - inferred conclusions with explicit reasoning;
   - unknowns and missing evidence;
   - stale or inaccessible evidence;
   - contradictions between Claims or Sources.
5. Do not treat an index summary, Wiki prose, or prior chat answer as original source evidence.

### 4. Decide whether source inspection is needed

1. Answer from accepted Wiki evidence when it fully supports the requested scope and the user did not request fresh source verification.
2. If evidence is insufficient, stale, ambiguous, or explicitly requested for verification, resolve the exact immutable Revision ID for the relevant Source through its responsible Adapter.
3. Confirm that the Adapter can reopen the required locators at that exact revision. A mutable branch, tag, path, filename, title, or URL alone is not an immutable revision.
4. Read only the smallest source units needed, guided by the selected Profile and question. Use bounded search / discovery when available, then read original source units; search results are navigation hints, not evidence.
5. Preserve Adapter-defined locators, Source IDs, immutable Revision IDs, and extraction provenance. If a locator cannot be reopened or the source is inaccessible, report the limitation rather than substituting a nearby unit or current revision.
6. The current Git Adapter is the only executable Adapter. If a question depends on an external non-Git Source or an unsupported / unreadable asset, identify the missing capability and answer only the supported portion.

### 5. Synthesize only when required

1. Establish evidence for each domain perspective independently before connecting them.
2. Keep requirements, design rationale, observed implementation, and test results as separate Claims.
3. State the exact relationship being assessed, its direction, applicability, and evidence on each side.
4. Use `architecture-synthesis` only for material cross-Source / cross-Profile reasoning. Do not infer conformance from similar names, diagrams, or structural resemblance.
5. If sources conflict, disclose the conflict and do not choose an authority without an explicit human decision or documented precedence.

### 6. Answer and preserve read-only behavior

1. Give a direct answer at the level requested; do not expand into unrelated concerns.
2. Cite the relevant Wiki Page / Claim and, for material factual statements, the original Source ID, immutable Revision ID, and Adapter-defined locator.
3. For Git, include repository, full commit SHA, and path / line / symbol / configuration locator where available.
4. State whether the answer relies on accepted Wiki Evidence, whether the original Source was reopened during this Query, and any remaining unknown or uninspected scope.
5. Keep Query read-only, including Wiki files and the operation log. Read-only source inspection does not authorize Wiki writes.
6. Append a redacted query event only when explicitly requested or an existing Wiki-local `query_logging` policy authorizes log-only writes. A strict read-only request overrides that policy. An enabled policy never authorizes Page / Claim / Evidence changes, commits, or publication.
7. If the user explicitly requests saving / documenting / updating the finding, route only that authorized writeback to `skills/wiki-update/SKILL.md` in Query Capture mode. A normal question is not permission to write. Capture is a separate candidate change with the ordinary quality gates; it does not make this answer accepted knowledge.

## Output format

- Direct answer.
- Selected Profile IDs and why they apply.
- Relevant accepted Wiki Pages / Claims and their actual publication state.
- Relevant Source IDs / immutable Revision IDs / Adapter-defined locators.
- Whether source units were reopened during this Query.
- Verified facts, inferences, unknowns, stale evidence, conflicts, and uninspected scope.
- Query event reference only if actually persisted, or an explicit not-persisted status when a requested event could not be saved.
- If Query Capture was explicitly requested: candidate Change ID, affected pages, and actual gate status, clearly separated from the direct answer.

Do not cite a Wiki summary as if it were the original Source. Preserve the underlying source provenance.
