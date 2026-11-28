---
name: code-wiki-update
description: Backward-compatible entry point for the shared Profile-driven Wiki Update workflow.
---

# code-wiki-update (compatibility entry point)

This path is retained for existing prompts and workflows that explicitly invoke `skills/code-wiki-update/SKILL.md`.

For new work, use `skills/wiki-update/SKILL.md`.

When this compatibility entry point is used:

1. Load `skills/wiki-update/SKILL.md` and follow its complete procedure.
2. Resolve the Profile scope from the affected knowledge and the user's explicit update objective. Do not force the `code` Profile merely because this legacy path contains `code` in its name.
3. Preserve the shared Source / Adapter revision checks, Profile attribution rules, Claim / Evidence provenance, human-edit protection, Update Report, unified Lint, human approval, and explicit publication boundaries.

This compatibility entry point does not add a separate Update workflow or capability.
