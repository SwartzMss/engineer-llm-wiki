# System Wiki Page Template

Use when cross-Process synthesis is in scope. A System page is not required for every single-Process Ingest.

## Minimum content

- Common page metadata from `docs/wiki-schema.md`, scoped to the System.
- System purpose / boundary, supported by Claims and Evidence.
- Process inventory linked to the Source Manifest.
- Cross-Process relationships that are relevant to the selected integration question.
- Material conflicts, unknowns, and coverage limitations.

## Optional synthesis topics

Add only when relevant and supported:

- architecture / process map;
- runtime dependencies;
- inter-process interfaces and contracts;
- startup / shutdown / suspend / resume workflows;
- data flow and ownership;
- platform differences;
- deployment and security boundaries.

For every relationship, identify endpoints, relationship type, profile scope when relevant, evidence, and status. Verify both sides of interfaces where possible. Do not infer runtime behavior from build dependencies.

A complete System page is not a requirement to create a separate Interface or Workflow page for every relationship or sequence.
