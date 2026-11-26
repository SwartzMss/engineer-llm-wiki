# Platform Profile Page Template

Create a separate Profile page only when profile-specific facts form a useful, reusable body of knowledge. The Source Manifest may record profile identity and applicability without requiring a detailed Profile page.

## Minimum content

- Profile ID (`qnx`, `android`, or `linux-tbox`).
- OS and confirmed deployment context.
- Applicability status and source repositories / revisions.
- Claims and Evidence supporting material facts.

## Optional attributes

Record only values actually inspected or explicitly confirmed:

- CPU / architecture, OS release, BSP / vendor;
- init / service manager and toolchain;
- filesystem / mount layout and resource constraints;
- IPC, service discovery, logging, diagnostics;
- device / resource access, security model;
- package / deployment model;
- startup, shutdown, suspend / resume, recovery, update, and failure behavior.

Process applicability may be shown as a table when it helps navigation. Do not infer support from repository-level observations. Compare profiles only where both sides have been inspected. Omit empty fields and sections.
