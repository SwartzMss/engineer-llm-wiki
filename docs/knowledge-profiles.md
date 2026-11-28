# Knowledge Profiles

## 1. Purpose

A Knowledge Profile defines how the Wiki should understand a class of engineering questions. It supplies a reasoning lens, not a source parser or a separate Wiki implementation.

Profiles are deliberately lightweight. They help the Agent ask useful questions and preserve important semantic distinctions without requiring every possible entity or field to be created in advance.

## 2. Profile boundary

A Knowledge Profile may define:

- The first-pass questions that help a reader understand the subject.
- Optional concepts and their meanings.
- Relationship types and evidence requirements.
- Common distinctions, ambiguity traps, and scope rules.
- Task-specific extraction guidance and acceptance criteria.
- Optional page organization conventions when they materially improve navigation.

A Profile must not:

- Own file-format parsing or source revision resolution.
- Require every listed concept, page, or field on every run.
- Introduce a large global schema for one-off questions.
- Duplicate the shared Claim / Evidence / Source Manifest / Page-Source Map model.
- Treat a source title, filename, directory, or diagram label as proof of domain meaning.
- Override the source Adapter's access, revision, or locator guarantees.

The user's question and the inspected sources determine which Profile is useful and how deeply it should be applied.

## 3. Profile selection

1. Interpret the question and expected useful answer.
2. Identify the relevant sources and resolve their immutable revisions through the appropriate Adapters.
3. Select the smallest Profile set that explains the question.
4. Derive a task-local extraction contract only when multiple attributes, comparisons, or relationships need explicit tracking.
5. Keep irrelevant Profile concepts inactive.
6. If multiple Profiles are required, keep their different kinds of claims distinct and connect them only through evidence-backed relationships.

A Profile may be applied to more than one source family. A source may be interpreted through more than one Profile. There is no required one-to-one mapping.

## 4. Initial profiles

### Code Knowledge Profile

**Purpose:** Explain what a software repository does and how its important behavior is implemented.

Start from the perspective of a reader who has not seen the repository before:

- What problem does this repository solve?
- What are its major responsibilities and boundaries?
- Where does execution or data entry begin?
- What are the main execution and data paths?
- Which components or interfaces are important to understanding those paths?
- What configuration, build, platform, or deployment variants materially change the answer?
- What remains unknown or needs deeper investigation?

Potential concepts include Repository, Module, Component, Interface, Runtime Flow, Dependency, Configuration Variant, Build / Deployment, and Test. These are optional; create only what the question and evidence justify.

Do not default to exhaustive function inventories, AST extraction, call graphs, security audits, or every possible engineering concern. Deeper analysis is question-driven.

### Spec / Design Knowledge Profile

**Purpose:** Explain what an engineering system is required or intended to do, the rationale and constraints, and how the design is described by its source material.

Start from the perspective of a reader who has not seen the document set before:

- What system or scope do these materials describe?
- What problem or requirement is being addressed?
- What is the intended high-level solution?
- What are the important responsibilities and boundaries?
- What are the key interfaces and expected workflows?
- Which constraints, variants, assumptions, and dependencies affect the design?
- How is the design expected to be verified?
- Which statements conflict, remain ambiguous, or lack supporting detail?

Potential concepts include System, Requirement, Design, Component, Interface, Workflow, Constraint, Verification, and Diagram. These are optional, not a mandatory inventory.

Preserve the normative strength of source statements. Do not turn a recommendation into a requirement, an illustrative diagram into a runtime guarantee, or a verification intention into evidence that a test passed.

### Architecture Synthesis Profile

**Purpose:** Explain how multiple sources describe a system's boundaries, responsibilities, interactions, and lifecycle.

Use this Profile only when the question genuinely spans sources or domains. It may connect:

- Design intent from specifications.
- Observed implementation from code.
- Declared interface contracts.
- Test intent and actual test evidence.
- Deployment and configuration descriptions.

Do not assume these views agree. Keep source-specific Claims distinct and represent a relationship such as implements, conforms_to, differs_from, or contradicts only when its semantics and evidence are clear. A conflict is a finding, not an invitation for the Agent to choose an authority without a human decision.

## 5. Shared knowledge model

All Profiles use the same Wiki Core:

- **Page** explains a useful scope or question.
- **Claim** records one atomic, scoped statement.
- **Evidence** records the exact source revision and locator.
- **Source Manifest** records source identity and revision history.
- **Page-Source Map** records page / Claim dependencies on Evidence.
- **Change Set** records the candidate knowledge change and its review boundary.

A Profile may suggest an optional concept or relation, but it does not create a separate storage engine or evidence system. If a concept is needed only once, keep it in page prose or a task-local extraction contract.

## 6. Question-driven schema evolution

A task-local field or concept may be proposed for shared schema only when:

1. Its meaning and value type are stable.
2. It recurs across independent questions or sources, or a real downstream consumer needs it.
3. Its extraction and evidence rules can be stated clearly.
4. Unknown, not-applicable, stale, and conflicting states are defined where relevant.
5. It adds value beyond an ordinary Claim, page section, or existing relationship.
6. Versioning, compatibility, migration, and Lint implications are understood.

Do not modify the global schema silently during Ingest or Query. Record a proposal and review it separately. Prefer the smallest model that preserves evidence and answers real questions.

## 7. Cross-profile consistency

When two Profiles describe the same system from different perspectives:

- Keep design intent and observed implementation as different Claim scopes or types.
- Keep source revisions and locators attached to each Claim.
- Do not infer implementation from a requirement or design from implementation alone.
- Record contradictions and applicability boundaries explicitly.
- Use tests as evidence only for what the tested configuration and assertion demonstrate.
- Request human resolution when a conflict changes an engineering decision.

Cross-profile synthesis happens inside a bounded Ingest task. It does not require a separate Integrate Skill or a separate Wiki.
