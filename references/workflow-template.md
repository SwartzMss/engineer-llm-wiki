# Workflow Wiki Page Template

Use this template only when a multi-step lifecycle or execution sequence is part of the question or is durable knowledge worth reusing. Do not create a Workflow page for every sequence inferred from source order.

## Minimum workflow record

- Workflow ID and display name.
- Workflow type, when known.
- Participating Process / Component IDs, when known.
- Profile and source revision scope.
- Trigger and preconditions.
- Ordered steps with actor, action, expected result, and Evidence.
- Status and known limitations.

## Add only relevant details

Depending on the workflow, include synchronization / acknowledgement, timeouts, persistent state, resource ownership, state transitions, failure detection, recovery / fallback, and profile-specific behavior.

A sequence requires evidence that supports the ordering. A static call graph or textual proximity alone does not prove runtime execution order.

Unknown steps and uninspected participants must remain explicit. Omit empty sections.
