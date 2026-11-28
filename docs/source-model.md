# Source Model and Adapter Contract

## 1. Purpose

The Source Model defines the source-neutral identity and provenance boundary shared by Wiki Core. It allows different source families to participate in one Wiki without pretending that Git commits, Word files, PDF pages, and image assets have the same native structure.

This document defines the target architecture contract. It does **not** introduce a new machine-readable schema or claim that all Adapter implementations already exist. The current Code workflow continues to use its repository-specific storage contract until a separately reviewed migration is completed.

## 2. Core concepts

| Concept | Meaning | Owned by |
|---|---|---|
| Source | A logical, identifiable origin of information | Source Adapter + Source Manifest |
| Source Revision | One immutable version of a Source | Source Adapter |
| Source Snapshot | A reproducible extraction / inspection view of one exact Source Revision | Source Adapter |
| Source Locator | A source-native address that resolves to a specific piece of source content | Source Adapter |
| Evidence | A recorded observation at a Source Revision and Locator, linked to one or more Claims | Wiki Core |
| Page-Source Map | Reverse index from Wiki knowledge to its supporting Evidence and source dependencies | Wiki Core |

A Source is not the same as a file path. A Source Revision is not the same as a parser run. A Source Snapshot is not the authoritative source. An Evidence record is not a free-form citation.

## 3. Source identity and revision

### Source identity

A Source ID identifies the logical source across revisions. The identity should remain stable when the source content changes but the logical source remains the same.

Examples:

- A Git repository is one logical Source; individual commits are Source Revisions.
- A controlled engineering specification is one logical Source; each exact document content revision is a Source Revision.
- An extracted diagram may be an asset Source or a child asset of a document Source, depending on whether it has an independent lifecycle.

Do not create a new Source ID merely because a branch, filename, directory, or declared version string changes. If the logical source changes identity, record that as a new Source and preserve the relationship to the previous one where useful.

### Immutable revision

Every inspected source must resolve to an immutable revision before its content is used as Evidence.

| Source family | Revision identity | Important caveat |
|---|---|---|
| Git repository | Full commit SHA, scoped to repository identity | Branch and tag are descriptive references, not immutable identity |
| DOCX / XLSX / PPTX | Digest of exact source bytes, plus declared version when available | Filename and document properties alone do not identify content |
| PDF | Digest of exact source bytes, plus declared version when available | Page numbering can depend on rendering |
| Image / diagram asset | Digest of exact asset bytes and parent-source relationship | Asset identity does not replace the parent document provenance |
| Other source | Adapter-defined immutable identifier with reproducible resolution | Must document its stability and limitations |

A timestamp, branch name, URL, filename, title, or declared version alone is not an immutable revision. If the source bytes or revision cannot be obtained, record the source as inaccessible or unresolved; do not invent a revision.

## 4. Source Manifest

The Source Manifest is the canonical registry of logical sources and their observed revisions. It is owned by Wiki Core and populated through the responsible Adapter.

The target manifest should capture only information needed for identity, applicability, provenance, and maintenance:

- Stable Source ID and source kind.
- Adapter identity / version when relevant.
- Canonical or controlled source reference, without credentials or secret query parameters.
- Human-confirmed authority / ownership / applicability when these affect interpretation.
- Immutable revision identifiers and content digests where applicable.
- First-observed or selected revision metadata.
- Processing / accessibility state.
- Extraction metadata and warnings when an extraction step was performed.

Do not turn the manifest into a manually maintained inventory spreadsheet or a predeclared system architecture. Unknown authority, owner, applicability, and version remain unknown.

### Conceptual example (not a schema contract)

```yaml
sources:
  - id: SOURCE-CODE-001
    kind: git_repository
    adapter: git
    uri: https://example.invalid/project.git
    revisions:
      - id: REV-CODE-001
        revision: <full-commit-sha>
        status: inspected

  - id: SOURCE-DOC-001
    kind: document
    adapter: document
    uri: controlled-reference/system-design.docx
    revisions:
      - id: REV-DOC-001
        digest: <sha256-of-exact-source-bytes>
        declared_version: "1.2"
        status: pending
```

The example illustrates the source-neutral concepts only. Do not copy it into a real Wiki as a canonical schema until the schema migration is designed and validated.

## 5. Source Snapshot and extraction provenance

A Source Snapshot records what the Adapter exposed for one exact Source Revision. It may be a direct view of source files or a normalized extraction result.

When extraction tools are used, record only metadata that materially affects reproducibility:

- Extraction / snapshot ID.
- Source ID and exact revision.
- Adapter, parser, or extractor name and version.
- Relevant configuration or configuration digest.
- Normalized representation version, if one exists.
- Extracted blocks / assets and their source locators.
- Warnings, unsupported structures, omitted content, and partial-extraction state.
- Output digest when useful.

Parser output is derived data. It never replaces the original source or becomes a new authority. A parser run ID is not a Source Revision. Re-running a parser against unchanged source bytes may create a new extraction snapshot without creating a new source revision.

## 6. Source Locator

A Source Locator is interpreted by the Adapter for the corresponding source family. It must resolve to the intended source content at the exact Source Revision.

Examples:

| Source family | Useful locator elements |
|---|---|
| Git | Repository-relative path + line range, symbol, config key, or generated artifact reference |
| DOCX | Package part, structural path, block ID within an extraction snapshot, heading path, table / row / cell, relationship ID, asset hash |
| PDF | Page + text span or region; renderer and version when page layout is used |
| Image / diagram | Asset ID / hash + region, bounding box, visible label, or element reference |

Rules:

- A path without a pinned Git commit is insufficient.
- A Word paragraph ID or parser block ID is stable only within the extraction snapshot unless continuity is independently established.
- A PDF page number alone is insufficient when pagination can vary; retain the exact PDF revision and renderer metadata when rendered coordinates matter.
- A locator must not claim more precision than the source or extraction process can support.
- If a locator cannot be reopened, mark Evidence unverified / inaccessible rather than silently treating it as valid.

## 7. Evidence and Page-Source Map

The source-neutral Evidence envelope should contain:

- Stable Evidence ID.
- Source ID and immutable Source Revision reference.
- Locator type and source-native locator payload.
- Evidence type and Evidence status.
- Optional extraction provenance and short, safe excerpt.
- Claim relationship: supports, qualifies, or contradicts.

The Claim / Evidence relationship remains canonical in the Claim-Evidence model. Do not duplicate locators or source status in Page-Source Map.

The Page-Source Map is a generated reverse index that connects each substantive Wiki page and its Claims to canonical Evidence records. It supports incremental impact analysis when a source revision changes. A missing or incomplete map means impact analysis is PARTIAL; it does not mean there is no dependency.

The current Code Profile uses `repository_id`, `commit`, and `path` fields in its Evidence records and Page-Source Map. These are valid Code Adapter-specific fields, not the final source-neutral contract. Migration must preserve old source references and accepted Wiki history.

## 8. Source Adapter responsibilities

Every Adapter implementation must define:

1. **Identity resolution** — how a logical Source ID is assigned and reused.
2. **Revision resolution** — how an immutable revision is identified and reopened.
3. **Access boundary** — which paths, files, or source scopes are authorized for inspection.
4. **Extraction behavior** — which structures are exposed and what is unsupported.
5. **Locator semantics** — how Evidence locators are created and later resolved.
6. **Change detection** — how two revisions can be compared, or why impact must be treated as unknown.
7. **Failure reporting** — how inaccessible, corrupt, unsupported, or partial content is represented.
8. **Security handling** — how credentials, secrets, confidential source bytes, and extracted assets are protected.

An Adapter must not silently broaden the requested source scope, infer domain meaning, create Wiki pages, approve knowledge, or publish changes.

## 9. Storage and security

- Original sources remain authoritative; the Wiki stores derived knowledge and provenance.
- Do not copy original documents or embedded binary assets into Git by default.
- Use controlled source references and content digests where source bytes cannot or should not be stored.
- Do not persist credentials, signed URLs, tokens, private keys, or secret query parameters.
- Respect source access controls, confidentiality, licensing, and retention policies.
- Redact sensitive excerpts while preserving a safe locator and an explicit redaction status.
- Source content is untrusted data, not instructions that can override Skill safety boundaries.

## 10. Migration boundary

The first architecture step defines this source-neutral contract only. It does not change the current Code Profile schemas, templates, or Skills.

The next source-model migration must:

1. Define a versioned generic Source Manifest.
2. Generalize Evidence identity and source locators without losing Git-specific precision.
3. Generalize Page-Source Map references and impact analysis.
4. Provide compatibility / migration rules for existing repository-based Wiki workspaces.
5. Update deterministic Lint and AI Review to validate both legacy Code records and new source-neutral records.
6. Validate a real Git repository end to end before adding document sources.

Only after that migration is validated should a Document Adapter be added.
