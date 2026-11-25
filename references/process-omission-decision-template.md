# Process Omission Decision Template

This record is a human authorization to omit one declared Process from the Wiki deliverables. It is not a Change Set approval and does not authorize publication.

```yaml
schema_version: 1
decision_id: <stable-decision-id>
process_id: <manifest-process-id>
decision: omit_from_wiki
decided_by: <human-project-owner-or-authorized-reviewer>
decided_at: <ISO-8601-timestamp>
reason: "<specific reason this Process should not have a dedicated Wiki overview>"
source_manifest:
  manifest_id: <manifest-id>
  schema_version: 2
  relevant_source_revisions:
    - repository_id: <implementing-repository-id>
      commit: <full-40-character-pinned-commit-sha>
evidence_refs: []
revisit_condition: null
```

## Rules

- The decision must be made explicitly by an authorized human; an AI agent may prepare the record but must not self-authorize omission.
- Bind the decision to the Source Manifest ID/schema version, the single Process ID, and the exact pinned revisions of its implementing repositories. Do not include the exact Manifest byte digest: the Manifest itself stores this decision_ref, so including its final digest here would create a circular hash dependency.
- Lint must verify that the decision's relevant_source_revisions match the current Manifest mappings and pinned commits for this Process. If those mappings or source revisions change, revalidate the decision.
- Name exactly one Process ID. A broad statement such as "ignore the remaining processes" is invalid.
- Use a non-empty reason. Add evidence references when the reason depends on source facts.
- Store the immutable record at `wiki/_meta/decisions/process-omission/<decision-id>.yaml` and set that exact path in the Process entry's `wiki_coverage.decision_ref`.
- If the Source Manifest changes materially, revalidate the decision. Do not silently reuse it against a different Process inventory or source snapshot.
- This record resolves only the Process page-delivery requirement. It does not make the overall Wiki Change Set approved or published.
