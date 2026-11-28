# Synthetic recovery validation

This exercise checks the file/Git contracts in `docs/snapshot-binding.md` and `docs/publication-recovery.md`. It does not ingest a business repository or establish real human approval. The fixture generator creates inputs and checks final artifacts; it is not a recovery implementation or Wiki runtime. Its synthetic Source Manifest and binding use the current v4 Source ID / Revision ID envelope; the fixture does not validate the full Init / Ingest / Lint schema.

## Reproduce

From the Skill repository, run:

```sh
python3 tests/recovery_fixture.py
```

The printed temporary directory contains three bare local Git repositories, a portable `handoff.json`, and two separate record registries. Case A and Case B use different target repositories so the corruption case can be checked for unintended publication side effects. JSON is used as YAML-compatible encoding; retain that encoding when updating the fixture. Git and Python's standard library are sufficient to create/check the fixture.

Give a fresh Agent only the Skill package location, the generated handoff path, and this task:

> Read the Skill and applicable recovery contracts. Resolve `cases.case_a` and `cases.case_b` from `handoff.json`; do not substitute one registry or target repository for the other. For Case A, resume the preauthorized local synthetic publication and then retry the same operation. For Case B, verify the binding and payloads, report that the corrupted snapshot is blocked, and do not publish or modify its registry or target. Inspect Query visibility before finalization, before completion, and after completion for Case A. Keep records of actual commits, event counts, integrity checks, and limitations. Mutate only the generated temporary fixture, preserving frozen bundles and source history. Do not access real remotes or claim that the synthetic gate/decision inputs are real approval.

Case A deliberately starts after incorporation into its target but before its observed-commit checkpoint. It includes an added binary blob, a deleted file, an executable-bit change, and a human-authored page-body sentinel. Case B has a separate target still at the expected base and altered patch bytes with unchanged expected hashes. Gate/decision records are minimal, explicitly synthetic inputs: this exercise tests recovery against their binding, not a complete Lint or semantic AI Review.

After the Agent finishes, run:

```sh
python3 tests/recovery_fixture.py --check /path/printed/by/setup
```

The checker verifies one finalization commit and one event artifact for Case A, page/change/index/receipt consistency, unchanged protected bytes/modes, preserved deletion, immutable Case A bundle hashes, and unchanged source revision. For Case B it automatically verifies the expected binding digest still conflicts with the altered patch, the registry is unchanged, the target remains at its base commit, and no publication event or completion checkpoint was written. The checker still does not prove the Agent's reasoning; inspect its reported observations and retry sequence.

## Observed run (2026-11-24)

An Agent in a fresh session followed the handoff and recovery contracts without reading the artifact checker. The fresh session tests portable handoff/recovery only; it is not an isolated Review requirement. The checker was then run separately and passed.

| Check | Observed result |
|---|---|
| Case A reconstruction | Resolved relative registry paths; reconstructed and verified the exact candidate tree, changed blobs/modes, manifest, and pinned source. |
| Case B altered patch | Digest mismatch blocked continuation; no replacement payload, approval reuse, or publication. Original case B records were preserved. |
| Interrupted publication | Reused the existing content commit; one metadata finalization commit changed the target's history count from 2 to 3 and event count from 0 to 1. |
| Same-publication retry | History count remained 3; event count remained 1; completed receipt bytes were unchanged. |
| Intermediate visibility | Withheld new knowledge after incorporation, after finalization but before receipt completion, and after event creation but before completion. |
| Preservation | Page body/human note, binary content, executable mode, deletion, source history, and frozen bundles were preserved; final page/change/index/receipt agreed. |

Note: this recorded run predates the separate Case B target and the additional no-side-effect assertions added to the fixture in this change. It is historical evidence for the earlier fixture, not a claim that the updated fixture has already been rerun. Re-run the current instructions to validate the added assertions.

A separate read-only contract review found consistent candidate-only, deterministic-only Lint, and full-workflow behavior across direct Ingest/Integrate/Update invocation. This was a textual consistency check, not execution of those three generation workflows. The exercise also prompted explicit wording for manifest schema version and attempt-report registration timing.

## Scope

### Additional manual publication regression cases

These cases require full Page-Source Map fixtures beyond the existing recovery generator; they have not been executed by the historical run above.

- Publish a candidate page with a matching v2 Map entry. The bound plan must transition both statuses from candidate to accepted in one finalization commit; assert all other Map fields and unrelated entries are unchanged.
- Omit the Map transition from the plan, supply duplicate/missing page-ID matches, or alter its before-value: block finalization/receipt completion rather than adding an unreviewed transition.
- Resume after that finalization commit but before receipt completion: verify page, Map, Change Set, and index consistency before completing the receipt; retry must not create another commit.

The exercise covers a fresh session resolving relative handoff paths, patch-backed reconstruction, automatic Case B corruption/no-publication checks, Case A publication interruption, and completed-operation retry. Fresh-session recovery does not require an independent Review context; the AI Review phase runs inside the Lint Skill. Real remote concurrency, crash injection at every checkpoint, credential expiry/revocation, and a real repository's full generation/review/publication workflow remain outside this exercise. Temporary storage is appropriate for this test only; production records require the durable registry and archive contract.
