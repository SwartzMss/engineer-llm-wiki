# Claim, Evidence, and Page-Source Mapping

## 1. Purpose

This document defines the traceability model connecting a human-readable Wiki statement to the exact source revision and locator that supports it. A page-level bibliography alone is insufficient: material claims MUST map to specific evidence records.

## 2. Canonical storage

For v0.1.0, store:
- Source Manifest at `wiki/_meta/source-manifest.yaml`;
- each Claim at `wiki/_meta/claims/<claim-id>.yaml`;
- each Evidence record at `wiki/_meta/evidence/<evidence-id>.yaml`;
- Page-Source Map at `wiki/_meta/page-source-map.yaml`;
- Change Set and run reports under `wiki/_meta/changes/<change-id>/`.

Human-readable Wiki pages reference stable Claim IDs in frontmatter or inline metadata. Do not duplicate the full Claim/Evidence record into multiple pages; link to the canonical record.

For approval binding, compute `source_manifest_digest` as SHA-256 over the exact UTF-8 bytes (LF line endings) of the committed `wiki/_meta/source-manifest.yaml`. Compute `diff_digest` as SHA-256 over the exact output bytes of `git diff --binary --no-ext-diff --no-renames <base_wiki_commit> <candidate_wiki_commit>`. Store both digests in the Change Set and Human Decision record; do not embed a self-referential digest inside the manifest.

For uncommitted candidates and external binding storage, follow docs/human-review.md section 4. Include new/deleted files through a temporary Git index and keep the resulting patch digest outside its own preimage. The frozen Change Set may reference an immutable external binding record instead of embedding its own commit/digest; reports and decisions use the resolved values.

## 3. Claim

A Claim is one atomic, reviewable statement. Split a paragraph when it contains independently verifiable facts. The Claim envelope is intentionally small; task-specific domain attributes belong in the page or a justified extension, not as mandatory fields on every Claim.

Minimum required fields:

| Field | Required | Meaning |
|---|---|---|
| `claim_id` | yes | Stable ID, unique within the Wiki |
| `statement` | yes | One atomic factual statement, in Simplified Chinese by default |
| `scope_type` | yes | Stable scope kind, such as `system`, `repository`, `process`, `module`, `interface`, `workflow`, `profile`, or `code_component` |
| `scope_id` | yes | Stable ID of the scoped entity |
| `status` | yes | Claim status from docs/state-machine.md |
| `evidence_refs` | yes | Evidence IDs with `supports` / `contradicts` / `qualifies`; empty only for an explicitly Unknown claim with a gap description |

Conditional / recommended fields:

| Field | When to include | Meaning |
|---|---|---|
| `profile_ids` | Only when the Claim is profile-specific | Profiles actually covered by the statement; omit for platform-neutral claims |
| `reasoning` | Required when status is `inferred` | Explicit reasoning chain |
| `assumptions` | When an inference depends on assumptions | Assumptions that could change the conclusion |
| `limitations` | When evidence is partial, indirect, or bounded | Scope and confidence limits |
| `last_verified_at` | Recommended after evidence validation | Timestamp of the most recent validation |

Claim IDs MUST remain stable when wording is refined. Create a new ID when the underlying fact or scope changes materially.

## 4. Evidence record

Core and conditional fields:

| Field | Required | Meaning |
|---|---|---|
| `evidence_id` | yes | Stable evidence identifier |
| `repository_id` | yes | Repository ID from Source Manifest |
| `commit` | yes | Full 40-character commit SHA |
| `path` | yes | Repository-relative path |
| `locator_type` | yes | `line_range`, `symbol`, `config_key`, `document_heading`, or `artifact` |
| `locator` | yes | Exact line range, symbol, key, heading, or artifact locator |
| `evidence_type` | yes | `implementation`, `declaration`, `configuration`, `build_graph`, `static_analysis`, `documentation`, `test`, or `history` |
| `status` | yes | Evidence status from docs/state-machine.md |
| `profile_ids` | conditional | Include only when the Evidence is profile-specific |
| `checked_at` | recommended | When the locator was last resolved |
| `excerpt` | optional | Short supporting excerpt; omit or redact sensitive content |

An evidence-to-claim link MUST also state its role: `supports`, `contradicts`, or `qualifies`.

### Optional static-analysis provenance

When an Evidence record is based on Tree-sitter or another static analyzer, retain the ordinary source fields above and add:

- `analysis_snapshot_ref`: candidate-relative path to the normalized Code Analysis Snapshot;
- `analysis_method`: `tree_sitter_assisted` or the applicable analyzer-assisted method;
- `parser_id`, exact `parser_version`, `grammar_id`, `grammar_version`, and `extractor_version` when parser-derived;
- `configuration_id` / `configuration_digest`, when build or profile configuration affects the observation;
- `analysis_artifact_ref`: candidate-relative normalized artifact path plus the exact JSONL line / record ID / JSON pointer;
- optional `source_span`: exact parser source span with byte offsets, 1-based line numbers, and zero-based byte columns; retain it when line ranges alone cannot distinguish multiple observations on one line;
- optional `provider_id`, exact `provider_version`, and `provider_artifact_ref` only when an external provider supplied the observation;
- the original repository-relative source path and symbol/line locator supporting the extracted fact.

The Evidence `path` and `locator` continue to identify the original source repository and source location. `source_span` disambiguates exact parser observations within that source locator; Tree-sitter columns are byte-based and zero-based. `analysis_artifact_ref` separately identifies the derived parser/analyzer record; do not put a candidate-Wiki path in the source `path` field. A Tree-sitter call-expression record proves only that a syntactic call expression was observed; it does not resolve the callee. A `calls` relation is verified only after call-site and target-resolution evidence is available. Static analysis does not by itself establish business intent, runtime reachability, platform support, or execution order. Generated diagrams are not source Evidence; their edges must point to Code Relations and underlying Evidence.

## 5. Claim-to-evidence rules

- The evidence must support the exact wording, not merely the general topic.
- Behavior claims should prefer implementation, configuration, and tests over comments or README text.
- A declaration proves that an interface is declared, not that it is invoked at runtime.
- A CMake DOT edge proves a configured build-target dependency only.
- Runtime dependency, IPC, and startup-order claims need evidence appropriate to those relationships.
- Profile-specific claims must be supported by evidence inspected for that profile.
- A common claim must be supported across every profile declared applicable to that claim.
- Negative claims require a bounded search scope and method. Prefer "No handler was found in the inspected paths at commit X" over a system-wide assertion.
- Inferred claims must expose the reasoning chain and assumptions.
- Static-analysis evidence must identify its parser/analyzer and exact version, grammar/extractor version when applicable, pinned source commit, analyzed scope, artifact locator, and known resolution limitations. Do not treat unresolved or heuristic matches as verified edges.
- A Mermaid diagram passing syntax validation is not semantic evidence; every material edge must map to source-backed Code Relations / Evidence.
- Unknown claims must identify the missing evidence or unresolved question.
- Do not copy secrets, tokens, private keys, personal data, or sensitive payloads into evidence excerpts. Preserve the locator and mark the evidence redacted where necessary.

## 6. Repository / Process / Profile mapping

Do not store platform applicability only at Repository level. A repository may contain multiple processes with different platform support.

Represent these separately:

1. Repository-to-Process mapping: `repository_id`, `process_id`, mapping status, evidence refs, notes.
2. Process-to-Profile mapping: `process_id`, `profile_id`, support status, evidence refs, notes.
3. Repository-to-Profile observation: optional inventory metadata; it does not by itself prove that every process in the repository supports that profile.

Mapping statuses:

- `confirmed`: direct evidence or explicit project-owner confirmation.
- `candidate`: plausible mapping awaiting confirmation.
- `unknown`: insufficient evidence.
- `rejected`: investigated and not applicable, with reason/evidence.

Process profile support statuses:

- `supported_verified`
- `present_unverified`
- `unsupported_verified`
- `unknown`

Never infer Process support from a repository name, folder, macro, or build option alone.

## 7. Page-source map

The Page-Source Map is the reverse index used by incremental update. It maps each Wiki page to the claims it contains, source repositories/revisions/paths, and dependent pages.

Required fields per substantive page:

- `page_id`, `path`, `page_type`, and `content_status`;
- `claim_ids` for the material Claims on that page;
- `source_refs` containing repository ID, full commit SHA, and the relevant paths / Evidence IDs.

Conditional / optional fields:

- `code_analysis_refs` only when a code-detail page actually uses a Code Analysis Snapshot;
- `depends_on_pages` only when downstream page dependencies are known;
- `last_reviewed_change_id`, `last_reviewed_wiki_commit`, and `last_reviewed_at` when review metadata is available.

A Page-Source Map entry MUST be updated only after its page and cited sources have actually been inspected. Do not create placeholder references or infer dependencies. It is not enough to update all commits globally.

## 8. Incremental invalidation

When a source repository changes:

1. Compare full old/new commit SHAs.
2. Identify changed paths.
3. Find evidence records and claims referencing those paths.
4. Mark affected evidence stale and affected claims stale until revalidated.
5. Traverse Page-Source Map dependencies to identify affected Interface, Workflow, and System pages.
6. Reinspect the changed source and surrounding context.
7. Revalidate both ends of affected interfaces and relationships where possible.
8. Update only affected pages; preserve unrelated human edits.
9. Rerun Lint and independent Review for the impact scope.
10. Require a new human decision for the new candidate snapshot.

If changed paths cannot be mapped reliably, mark the impact scope unknown and broaden review conservatively.

## 9. Example

```yaml
claims:
  - claim_id: process.telemetry.startup.qnx.001
    statement: "该进程在 QNX Profile 下由指定启动配置拉起。"
    scope_type: process
    scope_id: telemetry
    profile_ids: [qnx]
    status: verified
    evidence_refs:
      - evidence_id: ev.telemetry.init.001
        relation: supports
    limitations: "仅适用于记录的 QNX source revision。"

evidence:
  - evidence_id: ev.telemetry.init.001
    repository_id: telemetry-repo
    commit: "<40-character-full-commit-sha>"
    path: "etc/service.conf"
    locator_type: line_range
    locator: "12-24"
    evidence_type: configuration
    profile_ids: [qnx]
    status: valid
    checked_at: "YYYY-MM-DDThh:mm:ssZ"
```

The values above are illustrative placeholders, not claims about a real project.
