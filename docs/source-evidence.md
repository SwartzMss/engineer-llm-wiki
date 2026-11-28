# Source Evidence and Provenance

> **Scope:** This document defines evidence and locator conventions for Git-backed Sources. These conventions apply when any Knowledge Profile uses the Git Adapter; Profile-specific interpretation remains in the selected Profile guidance. The source-neutral record contract is defined in [Source Model](source-model.md) and [Claim / Evidence Model](claim-evidence-model.md). New v4 Evidence stores Git paths inside the Adapter-defined locator payload; this document does not define a global locator schema.

## 1. Purpose

The Wiki is a derived knowledge layer. Source code, build/configuration files, deployment definitions, tests, and maintained engineering documents remain authoritative. Every material claim must be traceable to the exact source revision from which it was derived.

The normative Claim, Evidence, and Page-Source Map data model is defined in docs/claim-evidence-model.md. Reusable record formats are in references/claim-template.md and references/page-source-map-template.md.

## 2. Required provenance

For the Git Adapter, record for each repository Source:
- stable Source ID;
- source path in the selected workspace; record a Git submodule path and pin only when that submodule contributes to the inspected scope;
- canonical repository identity when available;
- pinned full commit SHA as the immutable Revision ID;
- branch/tag as informational metadata only;
- AGENTS.md paths that were read;
- repository identity and the exact source revision used;
- ingestion timestamp.

Record build, runtime, or deployment-variant observations only when the repository and task require them. Do not assume one inspected variant represents all variants.

Never store credentials, access tokens, private keys, or secret values in the manifest or Wiki.

## 3. Evidence locator

Git Adapter locator examples:
1. Repository-relative path plus line range at a pinned commit.
2. Stable symbol/function/type plus file path and commit.
3. Configuration key or XML/JSON/YAML path plus file path and commit.
4. Document heading/section plus file path and commit.
5. Generated artifact path plus generation context and source commit.

A Git path without its full commit Revision ID is insufficient for a reviewed claim. A line number without a path is insufficient. A branch name is not a source revision.

## 4. Evidence types and status

Evidence types:
- implementation: executable source code;
- declaration: interface/header/type declaration;
- configuration: startup, permission, service, build, or deployment configuration;
- static_analysis: output from an explicitly used static-analysis tool, treated as derived evidence;
- documentation: maintained technical documentation or README;
- test: test code or test result that demonstrates behavior;
- history: commit or change record.

Evidence status is separate from Claim status:
- valid;
- unverified;
- stale;
- inaccessible;
- conflicting;
- redacted.

Prefer implementation/configuration evidence for behavior claims. Comments and README descriptions are context but do not override contradictory implementation evidence.

## 5. Claim-to-evidence mapping

Every material claim maps to one or more specific evidence records. Each link states whether the evidence supports, contradicts, or qualifies the claim. Avoid attaching a large generic source list to a page without showing which source supports which claim.

For each claim ask:
- Does the cited source support this exact statement?
- Is the source from the correct Source ID and immutable Revision ID?
- Does the evidence apply to the stated Source revision and any explicitly scoped variant?
- Does it prove behavior, or only a declaration/build dependency?
- Are relevant conditions, compile flags, feature guards, error paths, and configuration branches omitted?
- Is the statement atomic and bounded?

Inferred claims must include reasoning and assumptions. Unknown claims must identify the missing evidence. Negative claims must define the inspected scope and method.

## 6. Sensitive information

Do not copy credentials, tokens, private keys, personal data, or sensitive payloads into Wiki pages, reports, examples, or review artifacts.

When sensitive material is encountered:
- stop copying the excerpt;
- retain only a safe source locator and evidence metadata;
- set evidence status to redacted and record a non-sensitive reason;
- report the affected path and required handling without echoing the secret;
- follow the source project's incident/secret-handling procedure.

## 7. Tool-derived artifacts

If an external static-analysis or other analysis tool is explicitly used, record its exact version when available, source commit, analyzed scope, and artifact locator. Treat its output as derived candidate evidence and verify material findings against the original source. Do not treat generated dependency data as proof of runtime behavior or IPC.

## 8. Source revision changes

When a Git Source revision changes:
- compare full old/new commit SHAs;
- identify changed paths;
- mark evidence sourced from changed paths stale until revalidated;
- mark dependent claims and pages stale;
- use Page-Source Map to identify all dependent pages;
- revalidate both sides of affected interfaces/relationships where possible;
- preserve previous reviewed Wiki history.

Do not silently update the recorded source commit while leaving old evidence locators marked verified. If impact cannot be mapped reliably, mark it unknown and broaden review conservatively.

## 9. Evidence quality

A strong evidence record is specific, reproducible, scoped to the exact source revision and relevant configuration, and sufficient to support the exact claim. If evidence is indirect, mark the claim inferred and explain the reasoning. If the source cannot be inspected, mark unknown or inaccessible; never fabricate a locator.
