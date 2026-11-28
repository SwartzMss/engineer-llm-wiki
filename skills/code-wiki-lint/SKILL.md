---
name: code-wiki-lint
description: Backward-compatible entry point for the shared Profile-aware Wiki quality gate.
---

# code-wiki-lint (compatibility entry point)

This path is retained for existing prompts and workflows that explicitly invoke `skills/code-wiki-lint/SKILL.md`.

For new work, use the shared `skills/wiki-lint/SKILL.md`.

When this compatibility entry point is used:

1. Load `skills/wiki-lint/SKILL.md` and follow its complete procedure.
2. Resolve the Profile IDs from the candidate Change Set and Analysis Plan; do not force `code` when another Profile was actually used.
3. Preserve the same deterministic checks, same-context AI Review, report requirements, human approval boundary, and publication boundary.

This compatibility entry point does not add a separate workflow or capability.
