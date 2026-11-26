# Module Wiki Page Template

Use only for a repository-internal logical Module that adds durable value to the selected Process or engineering question. A Module is not automatically a Process, executable, service, or runtime boundary.

## Minimum metadata

Use the common page frontmatter from `docs/wiki-schema.md`, plus:

- `module_id`;
- `repository_id`.

Add parent/child Module IDs, Process mappings, Profile/build scope, and Code Analysis Snapshot references only when they are known and used.

## Overview

Describe the Module's evidenced responsibility and boundary. Preserve candidate / ambiguous grouping where the boundary is uncertain.

## Selected implementation details

Include only components that explain the Module or answer the active engineering question:

- important files, classes, functions, and public APIs;
- entry / registration points;
- state and resource ownership;
- callers / callees when verified;
- interfaces and dependencies;
- concurrency, failure, or lifecycle behavior when relevant.

Keep ordinary symbols in an index. Do not create a page for every function.

## Relations and diagrams (optional)

Record only useful, evidence-backed relations. Create diagrams only when they improve understanding and their semantics are supported by source evidence. A static call graph is not a runtime sequence.

## Task-specific findings

Use a task-specific extraction contract when several attributes or relations must be collected. Do not make the same set of fields mandatory for every Module.

## Unknowns and maintenance

Separate verified facts, inferences, unresolved relations, unsupported variants, and uninspected scope. Link material claims to Evidence and keep the Page-Source Map synchronized. Omit empty sections.
