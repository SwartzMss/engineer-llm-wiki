# Process Wiki Page Template

Use this as a lightweight starting point, not a mandatory field checklist. Every in-scope Manifest Process still needs a canonical overview page or an authorized omission / deferred disposition under `docs/process-coverage.md`. That coverage requirement does not require every topic below to be documented.

## Minimum page content

### Metadata

Use the common page frontmatter from `docs/wiki-schema.md`, plus `process_id`. Add profile IDs only when the page is profile-specific.

### Overview

Briefly state the responsibility and boundary that can be supported from inspected sources. Include the implementing Repository mapping and its evidence. If the boundary is unclear, preserve it as candidate / unknown.

### Evidence-backed findings

Add only the findings relevant to the current Analysis Tasks. Use Claims and exact Evidence for material statements. Useful topics may include:

- entry point and runtime responsibilities;
- lifecycle or startup behavior;
- important internal components;
- interfaces and runtime dependencies;
- data flow and resource ownership;
- concurrency and synchronization;
- security / permissions;
- deployment and configuration;
- platform-specific behavior.

Do not add a topic merely because it appears in this list. A single focused task may cover only one or two topics.

### Implementation map (optional)

| Repository ID | Module ID / page | Responsibility | Mapping status | Profile / build scope | Evidence refs |
|---|---|---|---|---|---|

Use only when repository-internal Module analysis adds value. Do not invent Module boundaries or duplicate detailed code pages.

### Open questions and limitations

Record material unknowns, conflicting evidence, uninspected profiles, and follow-up tasks. Distinguish an uninspected topic from an inspected topic whose value is Unknown.

## Optional reusable sections

Create a separate section or page only when the task, evidence, or downstream use warrants it:

- Lifecycle: start, ready, normal operation, shutdown, restart/recovery, suspend/resume.
- Interfaces: provider, consumer, mechanism, contract, compatibility, and evidence from both sides.
- Dependencies: build, runtime, communication, startup ordering, and external services.
- Data flow: inputs, processing, outputs, persistence, ownership, and failure behavior.
- Platform differences: only profiles actually inspected.
- Security: identity, permissions, trust boundaries, and resource access.
- Deployment: binaries, packages, configuration, service definitions, and required resources.

Omit unused sections completely. Do not leave blank headings or null placeholders.

## Maintenance

Keep Claim-Evidence and Page-Source Map references synchronized. Preserve accepted content and human edits. The Process page may grow incrementally as new questions are investigated.
