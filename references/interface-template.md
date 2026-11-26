# Interface Wiki Page Template

Use this template only when a process-to-process or process-to-external contract is important to the user's question or is likely to be reused. Do not create a page for every discovered API, socket, message, or function boundary.

## Minimum contract

- Interface ID and display name.
- Provider and consumer(s), when known.
- Purpose / boundary.
- Source revisions and exact Evidence.
- Status: verified / candidate / unknown / stale.

## Add only relevant contract details

Depending on the question and available evidence, include:

- mechanism: IPC / transport / API / endpoint / service / device;
- message, API, or data schema;
- required / optional fields, units, encoding, constraints;
- version and compatibility rules;
- connection, initialization, setup, teardown, and reconnect behavior;
- ordering, delivery, retry, timeout, and failure semantics;
- authentication, authorization, process identity, permissions, and trust boundary;
- profile-specific implementation differences.

Verify provider and consumer sides where possible. One-sided evidence remains candidate / unknown. Do not create empty sections or infer a contract from a declaration alone.

Every material contract statement must map to an atomic Claim and exact source Evidence.
