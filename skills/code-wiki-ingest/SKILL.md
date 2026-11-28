---
name: code-wiki-ingest
description: Backward-compatible entry point for Code Profile Ingest; delegates to the shared Source / Profile-driven Ingest workflow.
---

# code-wiki-ingest (compatibility entry point)

This path is retained for existing prompts and workflows that explicitly invoke `skills/code-wiki-ingest/SKILL.md`.

For new work, use the shared `skills/wiki-ingest/SKILL.md`.

When this compatibility entry point is used:

1. Load `skills/wiki-ingest/SKILL.md` and follow its complete workflow.
2. Select `code` as the active Knowledge Profile, unless the user's objective clearly requires a different Profile. If the objective is not Code-oriented, explain that this legacy entry point is Code-specific and route to the shared `wiki-ingest` entry point instead.
3. Do not duplicate or override the shared Ingest procedure in this file.
4. Preserve all shared Source Adapter, immutable revision, Claim / Evidence, Analysis Plan, Wiki Core, Lint, human approval, and publication requirements.

This compatibility entry point does not add a separate workflow or capability.
