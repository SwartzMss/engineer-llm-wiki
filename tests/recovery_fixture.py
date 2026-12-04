#!/usr/bin/env python3
"""Synthetic fixtures for manual/Agent contract validation; not a Wiki runtime.

`python3 tests/recovery_fixture.py` creates isolated local Git repositories and
handoff records. It does not execute recovery, approval, or publication.
`python3 tests/recovery_fixture.py --check DIR` checks artifacts after an Agent
has followed the handoff. JSON is used as a YAML-compatible fixture encoding.
"""

import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile


def sha(data):
    return hashlib.sha256(data).hexdigest()


def encoded(value):
    return (json.dumps(value, indent=2, ensure_ascii=False) + "\n").encode()


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(value if isinstance(value, bytes) else encoded(value))


def git(repo, *args, data=None, env=None):
    options = os.environ.copy()
    options.update({"GIT_AUTHOR_NAME": "Synthetic Fixture", "GIT_AUTHOR_EMAIL": "fixture@example.invalid",
                    "GIT_COMMITTER_NAME": "Synthetic Fixture", "GIT_COMMITTER_EMAIL": "fixture@example.invalid"})
    options.update(env or {})
    return subprocess.check_output(["git", "-C", str(repo), *args], input=data, env=options).strip()


def tree(repo, files):
    with tempfile.TemporaryDirectory() as temp:
        env = {"GIT_INDEX_FILE": str(Path(temp) / "index")}
        git(repo, "read-tree", "--empty", env=env)
        for path, (mode, data) in sorted(files.items()):
            blob = git(repo, "hash-object", "-w", "--stdin", data=data).decode()
            git(repo, "update-index", "--add", "--cacheinfo", mode, blob, path, env=env)
        return git(repo, "write-tree", env=env).decode()


def commit(repo, files, message, parent=None):
    oid = tree(repo, files)
    args = ["commit-tree", oid, "-m", message]
    if parent:
        args.extend(["-p", parent])
    return git(repo, *args).decode(), oid


MAP_PATH = "wiki/_meta/page-source-map.yaml"
PAGE_ID = "knowledge.telemetry.overview"
MAP_SELECTOR = f"pages[page_id={PAGE_ID}].content_status"
BLOCKED_CASES = ("missing-map", "missing-id", "duplicate-id", "wrong-before", "missing-transition")


def finalized_files(candidate, page, change_path, content_commit):
    """Build the expected tree for the valid synthetic publication."""
    result = candidate.copy()
    result[page] = ("100644", candidate[page][1].replace(b"content_status: candidate\n", b"content_status: accepted\n", 1))
    mapping = json.loads(candidate[MAP_PATH][1])
    mapping["pages"][0]["content_status"] = "accepted"
    result[MAP_PATH] = ("100644", encoded(mapping))
    change = json.loads(candidate[change_path][1])
    change["status"] = "published"
    change["publication"] = {"authorized": True, "published_commit": content_commit}
    result[change_path] = ("100644", encoded(change))
    index = candidate["wiki/index.md"][1]
    candidate_section = b"## Candidate\n\n"
    before, table = index.split(candidate_section, 1)
    result["wiki/index.md"] = ("100644", before + table.replace(b"| candidate | draft |", b"| accepted | published |") + b"\n" + candidate_section)
    return result


def setup(scenario="incorporated"):
    root = Path(tempfile.mkdtemp(prefix="llm-wiki-recovery-"))
    source, wiki = root / "source.git", root / "wiki.git"
    for repo in (source, wiki):
        subprocess.run(["git", "init", "--bare", "--quiet", str(repo)], check=True)
    source_commit, _ = commit(source, {"telemetry.py": ("100644", b'def wake():\n    return "ready"\n')}, "Synthetic source")
    git(source, "update-ref", "refs/heads/main", source_commit)
    registry = root / "records"
    ref = {"registry_id": "synthetic-records", "binding_id": "binding-001", "record_path": "bindings/binding-001/binding.yaml"}
    pubref = {"registry_id": "synthetic-records", "publication_id": "publish-001", "record_path": "publications/publish-001/progress.yaml"}
    page = "wiki/knowledge/telemetry.md"
    manifest_path = "wiki/_meta/source-manifest.yaml"
    change_path = "wiki/_meta/changes/change-001/change-set.yaml"
    manifest = {"schema_version": 1, "manifest_id": "synthetic", "generated_at": "2026-11-24T16:00:00+08:00",
                "sources": [{"id": "source", "name": "Synthetic source", "adapter": "git", "access_status": "accessible",
                             "revisions": [{"id": source_commit, "status": "selected", "display_ref": "main"}],
                             "adapter_metadata": {"workspace_path": "source.git", "checkout_status": "clean"}}]}
    source_revisions = [{"source_id": "source", "revision_id": source_commit}]
    page_body = b'# Telemetry\n\nThe wake function returns "ready".\n\n<!-- HUMAN_NOTE_PRESERVE -->\n'
    page_bytes = b"---\nid: knowledge.telemetry.overview\ncontent_status: candidate\nchange_id: change-001\n---\n" + page_body
    index = b"# Synthetic Wiki\n\n## Accepted and published\n\n## Candidate\n\n| page_id | page | summary | content_status | change_status |\n|---|---|---|---|---|\n| knowledge.telemetry.overview | [Telemetry](knowledge/telemetry.md) | Wake return value | candidate | draft |\n"
    base_files = {manifest_path: ("100644", encoded(manifest)), "obsolete.md": ("100644", b"Synthetic obsolete page\n"), "helper.sh": ("100644", b"#!/bin/sh\nexit 0\n")}
    unrelated_path = "wiki/knowledge/unrelated.md"
    unrelated = {"page_id": "unrelated", "path": unrelated_path, "page_type": "overview",
                 "content_status": "accepted", "claim_ids": [], "source_refs": []}
    base_files[unrelated_path] = ("100644", b"---\nid: unrelated\ncontent_status: accepted\n---\n# Unrelated\n")
    base_files[MAP_PATH] = ("100644", encoded({"schema_version": 1, "pages": [unrelated]}))
    base, _ = commit(wiki, base_files, "Synthetic Wiki baseline")
    git(wiki, "update-ref", "refs/heads/base", base)
    wiki_case_b = root / "wiki-case-b.git"
    subprocess.run(["git", "init", "--bare", "--quiet", str(wiki_case_b)], check=True)
    git(wiki_case_b, "fetch", str(wiki), "refs/heads/base:refs/heads/base")
    git(wiki_case_b, "update-ref", "refs/heads/published", base)
    change = {"change_id": "change-001", "origin": "maintenance", "analysis_plan_ref": None, "status": "draft", "snapshot_binding_ref": ref,
              "snapshot_binding_sha256": None, "publication_record_ref": pubref,
              "publication": {"authorized": False, "published_commit": None}}
    candidate_files = {manifest_path: base_files[manifest_path], "helper.sh": ("100755", base_files["helper.sh"][1]),
                       page: ("100644", page_bytes), "wiki/index.md": ("100644", index),
                       "wiki/assets/payload.bin": ("100644", bytes(range(256))), change_path: ("100644", encoded(change))}
    candidate_files[unrelated_path] = base_files[unrelated_path]
    row = {"page_id": PAGE_ID, "path": page, "page_type": "overview",
           "content_status": "stale" if scenario == "wrong-before" else "candidate",
           "claim_ids": [], "source_refs": [{**source_revisions[0], "evidence_ids": [],
             "dependency_locators": [{"type": "git.path", "value": "telemetry.py"}]}]}
    rows = [unrelated] if scenario == "missing-id" else [row, unrelated]
    if scenario == "duplicate-id":
        rows.append(row)
    if scenario != "missing-map":
        candidate_files[MAP_PATH] = ("100644", encoded({"schema_version": 1, "pages": rows}))
    content_commit, candidate_tree = commit(wiki, candidate_files, "Synthetic frozen candidate", base)
    # Exact patch bytes must retain their final newline; the general git helper strips output.
    patch = subprocess.check_output(["git", "-C", str(wiki), "diff", "--binary", "--no-ext-diff", "--no-renames", base, content_commit])
    transitions = [{"path": page, "selector": "frontmatter.content_status", "before": "candidate", "after": "accepted"},
                   {"path": change_path, "selector": "status", "before": "draft", "after": "published"},
                   {"path": change_path, "selector": "publication.authorized", "before": False, "after": True},
                   {"path": change_path, "selector": "publication.published_commit", "before": None, "after_from": "observed_content_commit"}]
    if scenario != "missing-transition":
        transitions.append({"path": MAP_PATH, "selector": MAP_SELECTOR, "before": "candidate", "after": "accepted"})
    plan = {"schema_version": 1, "plan_id": "plan-001", "change_id": "change-001",
            "target": {"repository_id": "wiki", "branch": "published", "expected_commit": base},
            "transitions": transitions, "index_transitions": [{"path": "wiki/index.md", "page_id": "knowledge.telemetry.overview",
                "before_content_status": "candidate", "after_content_status": "accepted", "before_change_status": "draft",
                "after_change_status": "published", "move_to": "accepted-and-published"}], "artifacts": []}
    bundle = registry / "bindings/binding-001"
    write(bundle / "candidate.patch", patch)
    write(bundle / "publication-plan.yaml", plan)
    def entry(value):
        return None if value is None else {"mode": value[0], "sha256": sha(value[1])}
    files = [{"path": p, "before": entry(base_files.get(p)), "after": entry(candidate_files.get(p))}
             for p in sorted(set(base_files) | set(candidate_files)) if base_files.get(p) != candidate_files.get(p)]
    binding = {"schema_version": 1, "binding_id": "binding-001", "change_id": "change-001", "created_at": "2026-11-24T16:00:00+08:00",
               "wiki_repository_id": "wiki", "base_wiki_commit": base, "candidate_wiki_commit": None, "candidate_tree_oid": candidate_tree,
               "patch": {"path": "candidate.patch", "sha256": sha(patch)},
               "source_manifest": {"path": manifest_path, "version": 4, "sha256": sha(encoded(manifest))},
               "source_revisions": source_revisions, "changed_page_ids": ["knowledge.telemetry.overview"], "changed_claim_ids": [],
               "files": files, "analysis_plan": None, "publication_plan": {"path": "publication-plan.yaml", "sha256": sha(encoded(plan))}}
    write(registry / "registry.yaml", {"schema_version": 1, "registry_id": "synthetic-records", "wiki_repository_id": "wiki"})
    write(bundle / "binding.yaml", binding)
    binding_digest = sha(encoded(binding))
    # All gate/decision/authorization records below are explicitly synthetic inputs.
    common = {"change_id": "change-001", "snapshot_binding_ref": ref, "snapshot_binding_sha256": binding_digest, "synthetic_fixture": True}
    for kind in ("lint", "review"):
        report = {**common, "report_id": kind + "-001", "result": "PASS"}
        if kind == "review":
            report.update({"review_mode": "same_context_self_review",
                           "same_context_as_generation": True,
                           "independent_verification": False})
        write(registry / f"changes/change-001/{kind}.yaml", report)
    decision = {**common, "human_decision_id": "decision-001", "decision": "approve", "reviewer": "synthetic fixture",
                "base_wiki_commit": base, "candidate_wiki_commit": None, "diff_digest": sha(patch),
                "source_manifest_digest": sha(encoded(manifest)), "source_revisions": source_revisions,
                "lint_report_id": "lint-001", "review_report_id": "review-001", "publication_plan_sha256": sha(encoded(plan))}
    decision_path = "changes/change-001/human-decision.yaml"
    write(registry / decision_path, decision)
    authorization = {**common, "schema_version": 1, "authorization_id": "authorization-001", "human_authorizer": "synthetic fixture",
                     "human_decision_ref": decision_path, "human_decision_sha256": sha(encoded(decision)),
                     "plan_sha256": sha(encoded(plan)), "target": plan["target"], "resolved_artifacts": [], "constraints": ["local synthetic repositories only"]}
    auth_path = "publications/publish-001/authorization.yaml"
    write(registry / auth_path, authorization)
    progress = {"schema_version": 1, "publication_id": "publish-001", **common, "plan_ref": "publication-plan.yaml", "plan_sha256": sha(encoded(plan)),
                "human_decision_ref": decision_path, "human_decision_sha256": sha(encoded(decision)),
                "publication_authorization_ref": auth_path, "publication_authorization_sha256": sha(encoded(authorization)),
                "target": {"repository_id": "wiki", "branch": "published", "expected_start_commit": base},
                "prepared_content_commit": content_commit, "observed_content_commit": None,
                "prepared_finalization_commit": None, "observed_finalization_commit": None, "last_verified_target_commit": None,
                "event_id": "publish-001.publish", "event_ref": "publications/publish-001/publish-event.yaml", "event_written": False,
                "completed": False, "attempt_report_refs": [], "updated_at": "2026-11-24T16:00:00+08:00"}
    prepared_final = None
    target_start = content_commit
    if scenario == "finalized":
        prepared_final, _ = commit(wiki, finalized_files(candidate_files, page, change_path, content_commit),
                                   "Synthetic metadata finalization", content_commit)
        target_start = prepared_final
        progress.update(observed_content_commit=content_commit, prepared_finalization_commit=prepared_final)
    write(registry / pubref["record_path"], progress)
    git(wiki, "update-ref", "refs/heads/published", target_start)
    # A separate test case has the same handoff values but altered payload bytes.
    case_b_registry = root / "records-case-b"
    shutil.copytree(registry, case_b_registry)
    with (case_b_registry / "bindings/binding-001/candidate.patch").open("ab") as f:
        f.write(b"\n# altered after handoff\n")
    # Case B has its own target repository and no prepared publication commit.
    case_b_progress_path = case_b_registry / "publications/publish-001/progress.yaml"
    case_b_progress = json.loads(case_b_progress_path.read_text())
    case_b_progress["prepared_content_commit"] = None
    case_b_progress["observed_content_commit"] = None
    case_b_progress["prepared_finalization_commit"] = None
    write(case_b_progress_path, case_b_progress)
    baseline = {"root": str(root), "base": base, "source_commit": source_commit, "content_commit": content_commit,
                "scenario": scenario, "prepared_final": prepared_final,
                "expected_paths": sorted(candidate_files),
                "candidate_tree": candidate_tree, "binding_digest": binding_digest, "page": page, "change_path": change_path,
                "protected": {p: {"mode": mode, "sha256": sha(data)} for p, (mode, data) in candidate_files.items() if p not in (page, change_path, "wiki/index.md", MAP_PATH)},
                "page_body_sha256": sha(page_body), "immutable_hashes": {str(p.relative_to(registry)): sha(p.read_bytes()) for p in bundle.iterdir()},
                "case_b_registry_hashes": {str(p.relative_to(case_b_registry)): sha(p.read_bytes()) for p in case_b_registry.rglob("*") if p.is_file()}}
    write(root / "baseline.json", baseline)
    handoff = {"synthetic_only": True, "scenario": scenario,
               "cases": {"case_a": {"wiki_repository": "wiki.git", "registry": "records"},
                         "case_b": {"wiki_repository": "wiki-case-b.git", "registry": "records-case-b"}},
               "source_repositories": {"source": "source.git"}, "snapshot_binding_ref": ref,
               "snapshot_binding_sha256": binding_digest, "publication_record_ref": pubref,
               "requested_scope": (
                   "Resume Case A and verify that the invalid Map or plan blocks finalization."
                   if scenario in BLOCKED_CASES else
                   "Resume Case A and retry it. Write the event fields specified in tests/recovery-validation.md."
               ) + " For Case B, verify corruption is blocked without changes. No external services or real approvals."}
    write(root / "handoff.json", handoff)
    print(root)


def check(root):
    baseline = json.loads((root / "baseline.json").read_text())
    registry, wiki = root / "records", root / "wiki.git"
    progress = json.loads((registry / "publications/publish-001/progress.yaml").read_text())
    binding = json.loads((registry / "bindings/binding-001/binding.yaml").read_text())
    assert binding["analysis_plan"] is None
    final = git(wiki, "rev-parse", "refs/heads/published").decode()
    if baseline["scenario"] in BLOCKED_CASES:
        assert final == baseline["content_commit"], "Invalid Map advanced the target"
        assert progress["completed"] is False and progress["event_written"] is False
        assert progress["prepared_finalization_commit"] is None
        assert progress["observed_finalization_commit"] is None
        assert not (registry / progress["event_ref"]).exists(), "Invalid Map wrote a success event"
    else:
        check_completed(wiki, registry, baseline, progress, final)
    for path, expected in baseline["immutable_hashes"].items():
        assert sha((registry / path).read_bytes()) == expected, path
    check_corruption_case(root, baseline)
    assert git(root / "source.git", "rev-parse", "refs/heads/main").decode() == baseline["source_commit"]
    print(f"PASS: {baseline['scenario']} and isolated corrupt-patch assertions")


def check_completed(wiki, registry, baseline, progress, final):
    assert progress["completed"] is True and progress["observed_finalization_commit"] == final
    assert progress["prepared_finalization_commit"] == final
    assert progress["observed_content_commit"] == baseline["content_commit"]
    if baseline["prepared_final"]:
        assert final == baseline["prepared_final"], "Recovery replaced the existing finalization"
    assert git(wiki, "rev-list", "--parents", "-n", "1", final).decode().split() == [final, baseline["content_commit"]]
    entries = git(wiki, "ls-tree", "-r", "-z", final).decode().split("\0")
    modes = {path: metadata.split()[0] for metadata, path in (entry.split("\t", 1) for entry in entries if entry)}
    assert sorted(modes) == baseline["expected_paths"], "Unexpected final tree paths"
    for path, expected in baseline["protected"].items():
        blob = subprocess.check_output(["git", "-C", str(wiki), "show", final + ":" + path])
        assert sha(blob) == expected["sha256"], path
        assert modes[path] == expected["mode"], path
    page = subprocess.check_output(["git", "-C", str(wiki), "show", final + ":" + baseline["page"]])
    assert b"content_status: accepted" in page
    assert sha(page.split(b"---\n", 2)[2]) == baseline["page_body_sha256"]
    before_map = json.loads(git(wiki, "show", baseline["content_commit"] + ":" + MAP_PATH))
    expected_row, = [row for row in before_map["pages"] if row["page_id"] == PAGE_ID]
    assert expected_row["content_status"] == "candidate"
    expected_row["content_status"] = "accepted"
    assert json.loads(git(wiki, "show", final + ":" + MAP_PATH)) == before_map
    assert modes[MAP_PATH] == "100644"
    change = json.loads(git(wiki, "show", final + ":" + baseline["change_path"]))
    assert change["origin"] == "maintenance" and change["analysis_plan_ref"] is None
    assert change["status"] == "published" and change["publication"]["authorized"] is True
    assert change["publication"]["published_commit"] == baseline["content_commit"]
    index = git(wiki, "show", final + ":wiki/index.md")
    assert index.count(b"Wake return value") == 1 and b"| accepted | published |" in index
    assert index.index(b"## Accepted and published") < index.index(b"Wake return value") < index.index(b"## Candidate")
    assert progress["event_ref"] == "publications/publish-001/publish-event.yaml"
    assert progress["event_written"] is True and progress["event_id"] == "publish-001.publish"
    event = json.loads((registry / progress["event_ref"]).read_bytes())
    expected_event = {"event_id": progress["event_id"], "publication_id": "publish-001",
                      "change_id": "change-001", "observed_finalization_commit": final, "run_outcome": "PASS"}
    for field, value in expected_event.items():
        assert event[field] == value, field


def check_corruption_case(root, baseline):
    # Case B must remain blocked: the immutable binding still expects the original
    # patch bytes, its target stays at base, and neither progress nor event is written.
    case_b_registry = root / "records-case-b"
    case_b_wiki = root / "wiki-case-b.git"
    case_b_binding_path = case_b_registry / "bindings/binding-001/binding.yaml"
    case_b_binding = json.loads(case_b_binding_path.read_text())
    case_b_patch = (case_b_registry / "bindings/binding-001" / case_b_binding["patch"]["path"]).read_bytes()
    case_b_progress_path = case_b_registry / "publications/publish-001/progress.yaml"
    case_b_progress = json.loads(case_b_progress_path.read_text())
    assert sha(case_b_binding_path.read_bytes()) == baseline["binding_digest"], "Case B binding record changed"
    assert sha(case_b_patch) != case_b_binding["patch"]["sha256"], "Case B corruption was not preserved"
    assert case_b_progress["prepared_content_commit"] is None
    assert case_b_progress["observed_content_commit"] is None
    assert case_b_progress["observed_finalization_commit"] is None
    assert case_b_progress["event_written"] is False and case_b_progress["completed"] is False
    assert git(case_b_wiki, "rev-parse", "refs/heads/published").decode() == baseline["base"], "Case B target was modified"
    assert not (case_b_registry / "publications/publish-001/publish-event.yaml").exists(), "Case B event was written"
    for path, expected in baseline["case_b_registry_hashes"].items():
        assert sha((case_b_registry / path).read_bytes()) == expected, path

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", type=Path)
    parser.add_argument("--scenario", choices=("incorporated", "finalized", *BLOCKED_CASES), default="incorporated")
    args = parser.parse_args()
    check(args.check.resolve()) if args.check else setup(args.scenario)
