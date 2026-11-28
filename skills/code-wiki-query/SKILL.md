---
name: code-wiki-query
description: Backward-compatible entry point for the shared Profile-driven Wiki Query workflow.
---

# code-wiki-query (compatibility entry point)

This path is retained for existing prompts and workflows that explicitly invoke `skills/code-wiki-query/SKILL.md`.

For new work, use `skills/wiki-query/SKILL.md`.

When this compatibility entry point is used:

1. Load `skills/wiki-query/SKILL.md` and follow its complete procedure.
2. Select Profiles from the user's knowledge objective and the accepted knowledge being queried. Do not force the `code` Profile merely because this legacy path contains `code` in its name.
3. Preserve the shared accepted / published trust policy, exact Source provenance, read-only default, query logging policy, and explicit Query Capture authorization boundary.

This compatibility entry point does not add a separate Query workflow or capability.
