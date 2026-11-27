# Repository Inventory Page Template

Create a Repository page only when it adds durable navigation or source-inventory value. The Source Manifest remains the canonical pinned repository inventory.

## Minimum content

- Repository ID and display name.
- Canonical remote without credentials, if available.
- Superproject / submodule path.
- Expected and checked-out full commit SHAs and checkout status.
- Evidence-backed repository purpose / known limitations.

## Optional inventory

Add only when useful:

- AGENTS.md paths and read status;
- build systems, languages, executables, service definitions;
- deployment/configuration artifacts and maintained documentation;
- optional CMake DOT result and configure context;
- selected Module Tree / high-value Module pages;
- Code Analysis Snapshot and optional parser/provider provenance, only when Code Analysis ran;
- Optional Process or platform observations only when evidenced and relevant;
- toolchain prerequisites, inaccessible paths, and security-sensitive paths (never copy secret values).

Do not turn this page into a duplicate Source Manifest or exhaustive file inventory. Do not infer Process boundaries or runtime behavior from repository metadata alone.
