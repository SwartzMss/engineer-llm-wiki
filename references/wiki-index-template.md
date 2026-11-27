# Wiki Index Template

Render at `wiki/index.md` in Simplified Chinese by default. All links are relative to this file. This is a shape to fill, not example project knowledge. Remove placeholder rows and empty groups; an empty Wiki explicitly states that no published knowledge exists.

```markdown
# <Repository or Wiki name> Wiki

<Scope of this Wiki and how to identify published versus candidate knowledge.>

Maintenance instructions: [AGENTS.md](../AGENTS.md)
Operation history: [Log](log.md)

## Accepted and published knowledge

### <Knowledge category>

| Page ID | Page | One-line summary | Optional scope | Content status | Owning change / publication state |
|---|---|---|---|---|---|
| <stable-page-id> | [<title>](<relative-page-path>) | <summary supported by this page> | <repository / configuration scope, if relevant> | accepted | [<change-id>](<relative-change-record-path>) / published |

## Candidate, stale, and historical knowledge

| Knowledge category / Page ID | Page | One-line summary | Optional scope | Content status | Owning change / publication state |
|---|---|---|---|---|---|
| <category> / <stable-page-id> | [<title>](<relative-page-path>) | <bounded summary> | <repository / configuration scope, if relevant> | <actual-status> | [<change-id>](<relative-change-record-path>) / <actual-change-status> |
```

Index every substantive page in this snapshot once. Do not list each `_meta` record, Analysis Plan run summary, or operational recovery record as a knowledge page. Retained historical pages remain labeled and linked; pending deletions must not make accepted pages vanish from accepted navigation. Derive visibility from page **and** Change Set state, not from a Claim's `verified` status. Follow docs/wiki-maintenance.md for publication transitions and missing-index fallback.
