#!/usr/bin/env python3
"""Tests for offline Tree-sitter wheelhouse validation and installation policy."""
from __future__ import annotations

import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "code_analysis"))
import install_tree_sitter as installer  # noqa: E402


FAKE_WHEELS = [
    ("tree_sitter-0.26.1-cp310-cp310-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl", "tree-sitter", "0.26.1", "cp310", "cp310", "linux"),
    ("tree_sitter-0.26.1-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl", "tree-sitter", "0.26.1", "cp312", "cp312", "linux"),
    ("tree_sitter-0.26.1-cp310-cp310-win_amd64.whl", "tree-sitter", "0.26.1", "cp310", "cp310", "windows"),
    ("tree_sitter-0.26.1-cp312-cp312-win_amd64.whl", "tree-sitter", "0.26.1", "cp312", "cp312", "windows"),
    ("tree_sitter_c-0.24.2-cp310-abi3-manylinux1_x86_64.manylinux_2_28_x86_64.manylinux_2_5_x86_64.whl", "tree-sitter-c", "0.24.2", "cp310", "abi3", "linux"),
    ("tree_sitter_c-0.24.2-cp310-abi3-win_amd64.whl", "tree-sitter-c", "0.24.2", "cp310", "abi3", "windows"),
    ("tree_sitter_cpp-0.23.4-cp39-abi3-manylinux_2_17_x86_64.manylinux2014_x86_64.whl", "tree-sitter-cpp", "0.23.4", "cp39", "abi3", "linux"),
    ("tree_sitter_cpp-0.23.4-cp39-abi3-win_amd64.whl", "tree-sitter-cpp", "0.23.4", "cp39", "abi3", "windows"),
]


def make_wheelhouse(root: Path) -> Path:
    root.mkdir(parents=True)
    entries = []
    sums = []
    for filename, package, version, python_tag, abi_tag, os_name in FAKE_WHEELS:
        content = ("test-wheel:" + filename).encode("utf-8")
        path = root / filename
        path.write_bytes(content)
        digest = hashlib.sha256(content).hexdigest()
        platform_tag = installer.parse_wheel_filename(filename)[4]
        entries.append({
            "filename": filename,
            "package": package,
            "version": version,
            "python_tag": python_tag,
            "abi_tag": abi_tag,
            "platform_tag": platform_tag,
            "os": os_name,
            "sha256": digest,
            "pypi_sha256": digest,
            "size_bytes": len(content),
        })
        sums.append(f"{digest}  {filename}")
    manifest = {
        "schema_version": 1,
        "source": "https://pypi.org",
        "package_versions": installer.EXPECTED_VERSIONS,
        "supported_targets": installer.SUPPORTED_TARGETS,
        "wheels": sorted(entries, key=lambda item: item["filename"]),
    }
    (root / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    sum_lines = [f"{item['sha256']}  {item['filename']}" for item in sorted(entries, key=lambda item: item["filename"])]
    (root / "SHA256SUMS").write_text("\n".join(sum_lines) + "\n", encoding="utf-8")
    return root


class TargetDetectionTests(unittest.TestCase):
    def test_detects_linux_and_windows_targets(self):
        self.assertEqual(
            installer.detect_target("linux", "x86_64", "3.10"),
            {"os": "linux", "architecture": "x86_64", "python": "3.10"},
        )
        self.assertEqual(
            installer.detect_target("win32", "AMD64", "3.12"),
            {"os": "windows", "architecture": "x86_64", "python": "3.12"},
        )

    def test_rejects_unsupported_python_and_architecture(self):
        with self.assertRaisesRegex(RuntimeError, "CPython 3.10 or 3.12"):
            installer.detect_target("linux", "x86_64", "3.11")
        with self.assertRaisesRegex(RuntimeError, "x86_64 only"):
            installer.detect_target("linux", "aarch64", "3.12")

    def test_rejects_unsupported_operating_system(self):
        with self.assertRaisesRegex(RuntimeError, "Linux/Windows"):
            installer.detect_target("darwin", "x86_64", "3.12")


class WheelhouseValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="code-wiki-wheelhouse-")
        self.addCleanup(self.temp.cleanup)
        self.wheelhouse = make_wheelhouse(Path(self.temp.name) / "wheelhouse")
        self.target = {"os": "linux", "architecture": "x86_64", "python": "3.12"}

    def test_verifies_complete_offline_wheelhouse(self):
        manifest = installer.verify_wheelhouse(self.wheelhouse, self.target)
        self.assertEqual(len(manifest["wheels"]), 8)

    def test_rejects_tampered_wheel(self):
        wheel = next(self.wheelhouse.glob("tree_sitter-0.26.1-cp312-*.whl"))
        wheel.write_bytes(b"tampered")
        with self.assertRaisesRegex(RuntimeError, "SHA256 mismatch"):
            installer.verify_wheelhouse(self.wheelhouse, self.target)

    def test_rejects_missing_wheel(self):
        wheel = next(self.wheelhouse.glob("tree_sitter_cpp-*.whl"))
        wheel.unlink()
        with self.assertRaisesRegex(RuntimeError, "Missing vendored wheel"):
            installer.verify_wheelhouse(self.wheelhouse, self.target)

    def test_rejects_unlisted_wheel(self):
        (self.wheelhouse / "unexpected.whl").write_bytes(b"unexpected")
        with self.assertRaisesRegex(RuntimeError, "unlisted or missing"):
            installer.verify_wheelhouse(self.wheelhouse, self.target)

    def test_rejects_target_not_in_wheelhouse(self):
        unsupported = {"os": "macos", "architecture": "x86_64", "python": "3.12"}
        with self.assertRaisesRegex(RuntimeError, "does not support this host"):
            installer.verify_wheelhouse(self.wheelhouse, unsupported)

    def test_rejects_checksum_manifest_mismatch(self):
        (self.wheelhouse / "SHA256SUMS").write_text("bad checksum\n", encoding="utf-8")
        with self.assertRaisesRegex(RuntimeError, "SHA256SUMS does not match"):
            installer.verify_wheelhouse(self.wheelhouse, self.target)


class OfflinePolicyTests(unittest.TestCase):
    def test_missing_wheelhouse_does_not_fall_back_to_network(self):
        with tempfile.TemporaryDirectory(prefix="code-wiki-no-wheelhouse-") as temp:
            root = Path(temp)
            (root / "scripts" / "code_analysis").mkdir(parents=True)
            (root / "scripts" / "code_analysis" / "requirements-tree-sitter.txt").write_text(
                "tree-sitter==0.26.1\ntree-sitter-c==0.24.2\ntree-sitter-cpp==0.23.4\n",
                encoding="utf-8",
            )
            with patch.object(installer, "installed_versions", return_value={}), \
                 patch.object(installer.subprocess, "run") as run:
                with self.assertRaisesRegex(RuntimeError, "never downloads packages"):
                    installer.install_tree_sitter(
                        root=root,
                        allow_pypi=False,
                        target={"os": "linux", "architecture": "x86_64", "python": "3.12"},
                    )
            run.assert_not_called()


if __name__ == "__main__":
    unittest.main(verbosity=2)
