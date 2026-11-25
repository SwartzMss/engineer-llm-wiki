#!/usr/bin/env python3
"""Tests for the optional Tree-sitter C/C++ extractor."""
from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from argparse import Namespace
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "code_analysis"))
import tree_sitter_extract as extractor  # noqa: E402

HAS_TREE_SITTER = all(importlib.util.find_spec(name) for name in ("tree_sitter", "tree_sitter_c", "tree_sitter_cpp"))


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

    @unittest.skipIf(HAS_TREE_SITTER, "Tree-sitter wheels are installed")
    def test_missing_parser_explains_binary_only_install(self):
        with self.assertRaisesRegex(RuntimeError, "only-binary=:all:"):
            extractor.load_parsers()


class ExtractorIntegrationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="code-wiki-tree-sitter-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "source"
        self.root.mkdir()
        self.output = Path(self.temp.name) / "candidate" / "tree-sitter"
        (self.root / "src").mkdir()
        (self.root / "include").mkdir()
        (self.root / "include" / "device.h").write_text(
            "#pragma once\nnamespace vehicle { class DeviceManager { public: void PrepareSuspend(); }; }\n",
            encoding="utf-8",
        )
        (self.root / "src" / "power.cpp").write_text(
            '#include "device.h"\n'
            "namespace vehicle {\n"
            "class PowerManager { public: int Suspend() { DeviceManager dm; dm.PrepareSuspend(); return 0; } };\n"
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
            output_dir=self.output, analysis_id=None, created_at="2026-11-25T00:00:00Z",
            profile=["qnx"], build_configuration_id="qnx-debug", include=["src", "include"], exclude=[],
            max_file_bytes=4 * 1024 * 1024, max_total_bytes=16 * 1024 * 1024, max_files=100,
        )
        values.update(overrides)
        return Namespace(**values)

    @unittest.skipUnless(HAS_TREE_SITTER, "optional Tree-sitter wheels are not installed")
    def test_extracts_components_unresolved_calls_and_provenance(self):
        metadata = extractor.run(self.args())
        self.assertEqual(metadata["analysis_method"], "tree_sitter_assisted")
        self.assertEqual(metadata["source_commit"], self.commit)
        self.assertFalse(metadata["parser"]["compile_configuration_applied"])
        components = [json.loads(line) for line in (self.output / "components.jsonl").read_text().splitlines()]
        relations = [json.loads(line) for line in (self.output / "relations.jsonl").read_text().splitlines()]
        evidence = [json.loads(line) for line in (self.output / "evidence.jsonl").read_text().splitlines()]
        names = {item["qualified_name"] for item in components}
        self.assertIn("vehicle::PowerManager", names)
        self.assertIn("vehicle::PowerManager::Suspend", names)
        calls = [item for item in relations if item["relation_type"] == "calls"]
        self.assertTrue(calls)
        self.assertTrue(all(item["resolution_status"] == "unresolved" for item in calls))
        self.assertTrue(all(item["verification_status"] == "unknown" for item in calls))
        self.assertTrue(any(item["relation_type"] == "includes" for item in relations))
        self.assertTrue(all(item["evidence_type"] == "static_analysis" for item in evidence))
        self.assertTrue(all(item["commit"] == self.commit for item in evidence))
        self.assertTrue(all(item.get("parser_artifact_locator") for item in components))
        self.assertTrue(all(item.get("parser_artifact_locator") for item in relations))
        self.assertTrue(all(item.get("analysis_artifact_ref") for item in evidence))
        self.assertTrue(all(item.get("parser_artifact_locator") for item in components))
        self.assertTrue(all(item.get("parser_artifact_locator") for item in relations))
        self.assertTrue(all(item.get("analysis_artifact_ref") for item in evidence))
        self.assertTrue((self.output / "manifest.json").is_file())
        self.assertTrue((self.output / "diagnostics.json").is_file())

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


if __name__ == "__main__":
    unittest.main(verbosity=2)
