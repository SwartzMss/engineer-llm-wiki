# Repository Inventory Page Template

## Metadata

- Repository ID:
- Display name:
- Canonical remote (without credentials):
- Superproject/submodule path:
- Expected pinned commit:
- Checked-out commit:
- Checkout status:
- AGENTS.md inventory/read status:
- Last inspected:

## 1. Repository purpose

Describe the repository's evidenced responsibility. Do not assume one repository equals one Process.

## 2. Build and source inventory

- Build systems:
- Languages:
- Executables / service definitions:
- Major deployment/configuration artifacts:
- Maintained engineering documentation:
- Optional CMake DOT result and configure context:

## 3. Repository-Internal Code Analysis

- Code Analysis Snapshot:
- Analysis method (Skill source inspection by default; optional Tree-sitter-assisted):
- Optional Tree-sitter runtime / grammar / extractor versions and artifact path:
- Parser coverage / syntax errors / skipped files:
- Optional Provider / version / configuration digest (only when actually used):
- Included / excluded source scope:
- Coverage and diagnostics:
- Module Tree:
- High-value Module pages:
- Unresolved relations / parser limitations:

Do not infer Process boundaries or runtime behavior from this section alone.

## 4. Implemented Processes

| Process ID | Mapping status | Responsibility | Evidence refs |
|---|---|---|---|

A repository may implement multiple processes. A process may span multiple repositories.

## 5. Platform observations

Repository-level platform observations are inventory hints only. Confirm actual support through Process-to-Profile mappings.

| Profile ID | Observation | Process IDs affected | Evidence refs |
|---|---|---|---|

## 6. Source and operational constraints

- Submodule pin / checkout constraints:
- Toolchain / build prerequisites:
- Inaccessible or uninitialized paths:
- Security-sensitive paths (do not copy secret values):
- Known limitations:

## 7. Claim-Evidence and open questions

Map material repository-level claims to exact source commits and locators. List unresolved process mappings, profile support, and source access gaps.
