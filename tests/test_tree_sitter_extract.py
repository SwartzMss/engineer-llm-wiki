#!/usr/bin/env python3
"""Tests for the required Tree-sitter C/C++ Code Analysis preflight and extractor."""
from __future__ import annotations

import builtins
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from argparse import Namespace
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "code_analysis"))
import tree_sitter_extract as extractor  # noqa: E402

HAS_TREE_SITTER = all(importlib.util.find_spec(name) for name in ("tree_sitter", "tree_sitter_c", "tree_sitter_cpp"))
SNAPSHOT_REF = "wiki/_meta/changes/change-1/code-analysis/synthetic-repo/snapshot.yaml"


class PureHelperTests(unittest.TestCase):
    def test_path_filter_matches_directory_and_glob(self):
        self.assertTrue(extractor.path_match("src/power/manager.cpp", ["src/power"]))
        self.assertTrue(extractor.path_match("src/power/manager.cpp", ["src/**/*.cpp"]))
        self.assertFalse(extractor.path_match("src/network/net.cpp", ["src/power"]))

    def test_default_exclusions_are_segment_based(self):
        self.assertTrue(any(part in extractor.EXCLUDED for part in Path("src/vendor/lib/a.cpp").parts))
        self.assertFalse(any(part in extractor.EXCLUDED for part in Path("src/provider.cpp").parts))

    def test_qualified_name_preserves_nested_scope(self):
        self.assertEqual(extractor.qualify("Suspend", ["vehicle", "PowerManager"]),
                         "vehicle::PowerManager::Suspend")
        self.assertEqual(extractor.qualify("::global_fn", ["vehicle"]), "global_fn")

    def test_nested_anonymous_scope_is_weak_identity(self):
        self.assertEqual(extractor.identity_quality("vehicle::(anonymous@20)::Manager"), "weak")
        self.assertEqual(extractor.identity_quality("vehicle::PowerManager"), "strong")

    def test_missing_parser_or_grammar_blocks_with_install_instructions(self):
        original_import = builtins.__import__

        for missing_module in ("tree_sitter", "tree_sitter_c", "tree_sitter_cpp"):
            with self.subTest(missing_module=missing_module):
                def import_without_selected_module(name, *args, **kwargs):
                    if name == missing_module:
                        raise ImportError(f"simulated missing {missing_module}")
                    return original_import(name, *args, **kwargs)

                with patch("builtins.__import__", side_effect=import_without_selected_module):
                    with self.assertRaisesRegex(RuntimeError, "Tree-sitter is REQUIRED") as raised:
                        extractor.load_parsers()

                self.assertIn("install_tree_sitter.py", str(raised.exception))
                self.assertIn("No automatic installation or Skill-only fallback", str(raised.exception))

    @unittest.skipUnless(HAS_TREE_SITTER, "pinned Tree-sitter wheels are required for version validation")
    def test_incompatible_parser_versions_block_analysis(self):
        wrong_versions = {
            "tree-sitter": "0.0.0",
            "tree-sitter-c": "0.24.2",
            "tree-sitter-cpp": "0.23.4",
        }
        with patch.object(extractor.importlib.metadata, "version",
                          side_effect=lambda name: wrong_versions[name]):
            with self.assertRaisesRegex(RuntimeError, "Unsupported Tree-sitter package versions"):
                extractor.load_parsers()


class ExtractorIntegrationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="code-wiki-tree-sitter-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "source"
        self.root.mkdir()
        self.candidate = Path(self.temp.name) / "candidate"
        self.output = self.candidate / "wiki" / "_meta" / "changes" / "change-1" / "code-analysis" / "synthetic-repo" / "tree-sitter"
        (self.root / "src").mkdir()
        (self.root / "include").mkdir()
        (self.root / "include" / "device.h").write_text(
            "#pragma once\nnamespace vehicle { class DeviceManager { public: void PrepareSuspend(); }; }\n",
            encoding="utf-8",
        )
        (self.root / "src" / "power.cpp").write_text(
            '#include "device.h"\n'
            "namespace vehicle {\n"
            "void DeviceManager::PrepareSuspend() {}\n"
            "void local();\n"
            "void local() {}\n"
            "class PowerManager { public: int Suspend() { DeviceManager dm; dm.PrepareSuspend(); dm.PrepareSuspend(); return 0; } };\n"
            "namespace { class Hidden {}; }\n"
            "}\n",
            encoding="utf-8",
        )
        subprocess.run(["git", "init", "-q", str(self.root)], check=True)
        subprocess.run(["git", "-C", str(self.root), "config", "user.name", "Tree-sitter Test"], check=True)
        subprocess.run(["git", "-C", str(self.root), "config", "user.email", "test@example.invalid"], check=True)
        subprocess.run(["git", "-C", str(self.root), "add", "."], check=True)
        subprocess.run(["git", "-C", str(self.root), "commit", "-qm", "fixture"], check=True)
        self.commit = subprocess.check_output(["git", "-C", str(self.root), "rev-parse", "HEAD"], text=True).strip()

    def args(self, **overrides):
        values = dict(
            repo_root=self.root, repository_id="synthetic-repo", source_commit=self.commit,
            output_dir=self.output, snapshot_ref=SNAPSHOT_REF, analysis_id=None,
            created_at="2026-11-25T00:00:00Z", profile=["qnx"],
            build_configuration_id="qnx-debug", include=["src", "include"], exclude=[],
            max_file_bytes=4 * 1024 * 1024, max_total_bytes=16 * 1024 * 1024, max_files=100,
        )
        values.update(overrides)
        return Namespace(**values)

    @unittest.skipUnless(HAS_TREE_SITTER, "pinned Tree-sitter wheels are required for parser integration tests")
    def test_extracts_snapshot_provenance_declarations_and_unique_call_sites(self):
        metadata = extractor.run(self.args())
        self.assertEqual(metadata["analysis_method"], "tree_sitter_assisted")
        self.assertEqual(metadata["source_commit"], self.commit)
        self.assertEqual(metadata["analysis_snapshot_ref"], SNAPSHOT_REF)
        self.assertFalse(metadata["parser"]["compile_configuration_applied"])

        components = [json.loads(line) for line in (self.output / "components.jsonl").read_text(encoding="utf-8").splitlines()]
        relations = [json.loads(line) for line in (self.output / "relations.jsonl").read_text(encoding="utf-8").splitlines()]
        evidence = [json.loads(line) for line in (self.output / "evidence.jsonl").read_text(encoding="utf-8").splitlines()]

        names = {item["qualified_name"] for item in components}
        self.assertIn("vehicle::PowerManager", names)
        self.assertIn("vehicle::PowerManager::Suspend", names)

        local_components = [item for item in components if item["qualified_name"] == "vehicle::local"]
        self.assertEqual(len(local_components), 1)
        local_id = local_components[0]["component_id"]
        local_relations = [item for item in relations if item["to_id"] == local_id and item["relation_type"] in ("declares", "defines")]
        self.assertEqual({item["relation_type"] for item in local_relations}, {"declares", "defines"})

        calls = [item for item in relations if item["relation_type"] == "calls"]
        self.assertGreaterEqual(len(calls), 2)
        self.assertTrue(all(item["resolution_status"] == "unresolved" for item in calls))
        self.assertTrue(all(item["verification_status"] == "unknown" for item in calls))
        same_line_calls = [item for item in calls if item["source_locators"][0]["locator"] == "6-6"]
        self.assertEqual(len(same_line_calls), 2)
        self.assertEqual(len({item["relation_id"] for item in same_line_calls}), 2)
        self.assertEqual(len({item["source_locators"][0]["start_byte"] for item in same_line_calls}), 2)

        includes = [item for item in relations if item["relation_type"] == "includes"]
        self.assertTrue(includes)
        self.assertTrue(all(item["resolution_status"] == "unresolved" for item in includes))
        self.assertTrue(all(item["to_id"].startswith("unresolved:include:") for item in includes))

        hidden = [item for item in components if item["qualified_name"].endswith("Hidden")]
        self.assertEqual(len(hidden), 1)
        self.assertEqual(hidden[0]["identity_quality"], "weak")

        self.assertTrue(all(item["analysis_snapshot_ref"] == SNAPSHOT_REF for item in components))
        self.assertTrue(all(item["analysis_snapshot_ref"] == SNAPSHOT_REF for item in relations))
        self.assertTrue(all(item["analysis_snapshot_ref"] == SNAPSHOT_REF for item in evidence))
        self.assertTrue(all(item["evidence_type"] == "static_analysis" for item in evidence))
        self.assertTrue(all(item["commit"] == self.commit for item in evidence))
        self.assertTrue(all(item["parser_artifact_locator"].startswith(
            "wiki/_meta/changes/change-1/code-analysis/synthetic-repo/tree-sitter/") for item in components))
        self.assertTrue(all(item["parser_artifact_locator"].startswith(
            "wiki/_meta/changes/change-1/code-analysis/synthetic-repo/tree-sitter/") for item in relations))
        self.assertTrue(all(item["analysis_artifact_ref"].startswith(
            "wiki/_meta/changes/change-1/code-analysis/synthetic-repo/tree-sitter/") for item in evidence))
        self.assertTrue(all("#L" in item["analysis_artifact_ref"] for item in evidence))
        self.assertTrue(any(item.get("source_span") for item in evidence))
        self.assertTrue((self.output / "manifest.json").is_file())
        self.assertTrue((self.output / "diagnostics.json").is_file())

    def test_run_blocks_before_file_discovery_when_parser_is_unavailable(self):
        error = RuntimeError(
            "Tree-sitter is REQUIRED for C/C++ Code Analysis; install the pinned prebuilt wheels."
        )
        with patch.object(extractor, "load_parsers", side_effect=error), \
             patch.object(extractor, "select_paths") as select_paths:
            with self.assertRaisesRegex(RuntimeError, "Tree-sitter is REQUIRED"):
                extractor.run(self.args())

        select_paths.assert_not_called()
        self.assertFalse(self.output.exists())

    def test_rejects_non_candidate_snapshot_ref(self):
        for invalid in ("../snapshot.yaml", "C:\\temp\\snapshot.yaml", "/tmp/snapshot.yaml"):
            with self.subTest(snapshot_ref=invalid):
                with self.assertRaisesRegex(RuntimeError, "--snapshot-ref"):
                    extractor.run(self.args(snapshot_ref=invalid))

    def test_rejects_dirty_tracked_worktree(self):
        (self.root / "src" / "power.cpp").write_text("// modified\n", encoding="utf-8")
        with self.assertRaisesRegex(RuntimeError, "worktree is dirty"):
            extractor.run(self.args())

    def test_rejects_output_inside_source_repository(self):
        with self.assertRaisesRegex(RuntimeError, "outside the read-only source repository"):
            extractor.run(self.args(output_dir=self.root / "analysis-output"))

    def test_rejects_nested_directory_as_repository_root(self):
        with self.assertRaisesRegex(RuntimeError, "Git worktree top-level"):
            extractor.run(self.args(repo_root=self.root / "src", output_dir=Path(self.temp.name) / "candidate"))

    @unittest.skipUnless(HAS_TREE_SITTER, "pinned Tree-sitter wheels are required for parser integration tests")
    def test_failed_write_does_not_leave_partial_snapshot(self):
        original = extractor.write_jsonl
        calls = {"count": 0}

        def fail_second_write(path, records):
            calls["count"] += 1
            if calls["count"] == 2:
                raise OSError("synthetic disk failure")
            return original(path, records)

        with patch.object(extractor, "write_jsonl", side_effect=fail_second_write):
            with self.assertRaisesRegex(OSError, "synthetic disk failure"):
                extractor.run(self.args())

        self.assertFalse(self.output.exists())
        self.assertEqual(list(self.output.parent.glob(".tree-sitter.tmp-*")), [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
