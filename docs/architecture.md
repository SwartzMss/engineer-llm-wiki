# Architecture

## 1. Design objective

Code LLM Wiki turns source repositories into a navigable, evidence-backed knowledge base. The default unit is a Repository at an exact commit. The workflow does not assume a particular product architecture, runtime model, language, operating system, or deployment topology.

## 2. Default workflow

```text
Source Repository + pinned revision
          |
          v
         Init
  identity / instructions / snapshot
          |
          v
        Ingest
  understand purpose and main paths
          |
          v
    Repository Wiki
  Pages + Claims + Evidence
          |
          +---- Query (read-only)
          |
          +---- Update (incremental)
          |
          v
         Lint
          |
          v
 Independent Review
          |
          v
 Human Approval
          |
          v
 Explicit Publication
```

Integrate is optional. Use it only when the user asks for a higher-level view across multiple repositories or when evidence shows that such synthesis is useful.

## 3. Minimal knowledge model

- **Repository**: source identity and pinned revision.
- **Page**: human-readable explanation of a useful repository scope.
- **Claim**: atomic factual or inferred statement.
- **Evidence**: exact source locator supporting, qualifying, or contradicting a Claim.
- **Page-Source Map**: reverse index for incremental invalidation.

Module, Component, Process, System, Interface, Workflow, Platform Profile, Relation, and Diagram are optional extensions. Their existence and shape follow the source code and questions; they are not prerequisites or mandatory outputs.

## 4. Repository understanding

The first useful Wiki pass should explain the repository's purpose, major areas, important entry points, main execution/data paths, dependencies, configuration, build/test conventions, and known limitations where evidence supports them.

This is a reasoning guide, not a mandatory checklist. Do not enumerate every directory, file, function, process, or relationship. Use the level of detail that makes the repository understandable and useful.

## 5. Evidence and relationships

Every material statement must be traceable to exact source evidence at a pinned commit. Distinguish declarations from implementations, build dependencies from runtime behavior, and observed behavior from inference.

Create relationships only when their endpoints, semantics, direction, and evidence are clear. Do not infer architecture from naming or directory structure.

## 6. Optional cross-repository synthesis

When multiple repositories participate in a larger system, Integrate may synthesize their documented responsibilities and evidence-backed relationships. Create a System page only when it adds value. Do not require a Process inventory or a predeclared repository-to-process mapping.

## 7. Quality and governance

Lint validates schema, IDs, references, evidence, links, source provenance, and state consistency. Independent Review challenges semantic correctness. Human approval and explicit publication remain separate. None of these gates require exhaustive entity/page coverage.
