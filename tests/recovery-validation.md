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

## Scope

### Map publication regression fixtures

Run setup separately with each `--scenario` value below. Execute the generated handoff against its isolated local repositories, then run `--check DIR`. Keep fixture records JSON encoded. A passing artifact check alone does not prove that a blocked case was attempted. Record the actual blocking reason during execution.

- `incorporated` starts after incorporation. Finalize Page and Map together and preserve the unrelated entry and all non-status Map values.
- `finalized` starts with the planned finalization already on the branch and an incomplete receipt. Complete the event and receipt using that commit, then retry and confirm the receipt bytes and event bytes stay unchanged.
- `missing-map`, `missing-id`, `duplicate-id`, `wrong-before`, and `missing-transition` start with the candidate content already incorporated. Identify the exact defect and leave the target at the content commit. No finalization commit/checkpoint or success event may be recorded and the receipt must stay incomplete.

For successful synthetic cases the event at the receipt's `event_ref` includes `event_id`, `publication_id`, `change_id`, `observed_finalization_commit`, and `run_outcome: PASS`. The checker validates these values alongside the complete final path set and direct commit parent.

The exercise covers a fresh session resolving relative handoff paths, patch-backed reconstruction, automatic Case B corruption/no-publication checks, Case A publication interruption, and completed-operation retry. Fresh-session recovery does not require an independent Review context; the AI Review phase runs inside the Lint Skill. Real remote concurrency, crash injection at every checkpoint, credential expiry/revocation, and a real repository's full generation/review/publication workflow remain outside this exercise. Temporary storage is appropriate for this test only; production records require the durable registry and archive contract.
