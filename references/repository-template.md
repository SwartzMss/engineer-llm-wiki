# Repository Inventory Page Template

Create a Repository page only when it adds durable navigation or source-inventory value. The Source Manifest remains the canonical pinned repository inventory.

## Minimum content

- Repository ID and display name.
- Canonical remote without credentials, if available.
- Source path in the selected workspace; record a Git submodule path and pin when a submodule contributes to the inspected scope.
- Expected and checked-out full commit SHAs and checkout status.
- Evidence-backed repository purpose / known limitations.

## Optional inventory

Add only when useful:

- AGENTS.md paths and read status;
- build systems, languages, executables, service definitions;
- deployment/configuration artifacts and maintained documentation;
- build-system and configuration details when useful;
- selected Module Tree / high-value Module pages;
- Optional architecture or configuration-variant observations only when evidenced and relevant;
- toolchain prerequisites, inaccessible paths, and security-sensitive paths (never copy secret values).

Do not turn this page into a duplicate Source Manifest or exhaustive file inventory. Do not infer architecture boundaries or runtime behavior from repository metadata alone.
