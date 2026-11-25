#!/usr/bin/env python3
"""Assemble and verify the offline Tree-sitter wheelhouse from CI artifacts."""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import sys
from pathlib import Path
from urllib.request import Request, urlopen

SUPPORTED_TARGETS = [
    {"os": "linux", "architecture": "x86_64", "python": "3.10"},
    {"os": "linux", "architecture": "x86_64", "python": "3.12"},
    {"os": "windows", "architecture": "x86_64", "python": "3.10"},
    {"os": "windows", "architecture": "x86_64", "python": "3.12"},
]


def read_pinned_requirements(path: Path) -> dict[str, str]:
    packages: dict[str, str] = {}
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.split("#", 1)[0].strip()
        if not line:
            continue
        if "==" not in line:
            raise RuntimeError(f"Expected an exact package pin in {path}: {line}")
        name, version = line.split("==", 1)
        packages[name.lower().replace("_", "-")] = version
    expected = {
        "tree-sitter": "0.26.1",
        "tree-sitter-c": "0.24.2",
        "tree-sitter-cpp": "0.23.4",
    }
    if packages != expected:
        raise RuntimeError(f"Unexpected Tree-sitter pins: {packages!r}; expected {expected!r}")
    return packages


def parse_wheel_filename(filename: str) -> tuple[str, str, str, str, str]:
    if not filename.endswith(".whl"):
        raise RuntimeError(f"Not a wheel file: {filename}")
    parts = filename[:-4].split("-")
    if len(parts) != 5:
        raise RuntimeError(f"Unexpected wheel filename: {filename}")
    distribution, version, python_tag, abi_tag, platform_tag = parts
    return distribution.lower().replace("_", "-"), version, python_tag, abi_tag, platform_tag


def wheel_os(platform_tag: str) -> str | None:
    if "win_amd64" in platform_tag:
        return "windows"
    if "manylinux" in platform_tag and "x86_64" in platform_tag and "aarch64" not in platform_tag:
        return "linux"
    return None


def validate_wheel_inventory(files: list[Path], packages: dict[str, str]) -> list[dict[str, str]]:
    records: list[dict[str, str]] = []
    seen: set[str] = set()
    for path in files:
        filename = path.name
        if filename in seen:
            continue
        seen.add(filename)
        distribution, version, python_tag, abi_tag, platform_tag = parse_wheel_filename(filename)
        if distribution not in packages or version != packages[distribution]:
            raise RuntimeError(f"Unexpected package/version in wheelhouse: {filename}")
        os_name = wheel_os(platform_tag)
        if os_name is None:
            raise RuntimeError(f"Unsupported wheel platform in wheelhouse: {filename}")
        if distribution == "tree-sitter":
            if python_tag not in ("cp310", "cp312") or abi_tag != python_tag:
                raise RuntimeError(f"Unexpected Tree-sitter runtime ABI: {filename}")
        elif distribution == "tree-sitter-c":
            if python_tag != "cp310" or abi_tag != "abi3":
                raise RuntimeError(f"Unexpected C grammar ABI: {filename}")
        elif distribution == "tree-sitter-cpp":
            if python_tag != "cp39" or abi_tag != "abi3":
                raise RuntimeError(f"Unexpected C++ grammar ABI: {filename}")
        records.append({
            "filename": filename,
            "package": distribution,
            "version": version,
            "python_tag": python_tag,
            "abi_tag": abi_tag,
            "platform_tag": platform_tag,
            "os": os_name,
        })

    expected_runtime = {
        (os_name, python_tag)
        for os_name in ("linux", "windows")
        for python_tag in ("cp310", "cp312")
    }
    actual_runtime = {
        (item["os"], item["python_tag"])
        for item in records if item["package"] == "tree-sitter"
    }
    if actual_runtime != expected_runtime:
        raise RuntimeError(f"Runtime wheel coverage mismatch: {actual_runtime!r}")

    for package, expected_python_tag in (("tree-sitter-c", "cp310"), ("tree-sitter-cpp", "cp39")):
        actual = {
            item["os"] for item in records
            if item["package"] == package and item["python_tag"] == expected_python_tag
        }
        if actual != {"linux", "windows"}:
            raise RuntimeError(f"{package} wheel coverage mismatch: {actual!r}")

    expected_counts = {"tree-sitter": 4, "tree-sitter-c": 2, "tree-sitter-cpp": 2}
    actual_counts = {name: sum(item["package"] == name for item in records) for name in packages}
    if actual_counts != expected_counts or len(records) != 8:
        raise RuntimeError(f"Expected exactly 8 supported wheels, found {actual_counts!r}")
    return sorted(records, key=lambda item: item["filename"])


def pypi_sha256(package: str, version: str, filename: str) -> str:
    url = f"https://pypi.org/pypi/{package}/{version}/json"
    request = Request(url, headers={"User-Agent": "code-llm-wiki-wheelhouse/1.0"})
    try:
        with urlopen(request, timeout=30) as response:
            payload = json.load(response)
    except Exception as exc:
        raise RuntimeError(f"Unable to verify {filename} against PyPI metadata: {exc}") from exc
    for release_file in payload.get("urls", []):
        if release_file.get("filename") == filename:
            digest = release_file.get("digests", {}).get("sha256")
            if digest:
                return digest
    raise RuntimeError(f"PyPI does not list the expected wheel: {filename}")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def assemble(input_dir: Path, output_dir: Path, requirements: Path) -> None:
    packages = read_pinned_requirements(requirements)
    candidates = sorted(input_dir.rglob("*.whl"))
    if not candidates:
        raise RuntimeError(f"No wheel artifacts found under {input_dir}")

    by_name: dict[str, Path] = {}
    for candidate in candidates:
        previous = by_name.get(candidate.name)
        if previous is not None:
            if sha256_file(previous) != sha256_file(candidate):
                raise RuntimeError(f"Conflicting artifacts have the same filename: {candidate.name}")
            continue
        by_name[candidate.name] = candidate

    records = validate_wheel_inventory(list(by_name.values()), packages)
    if output_dir.exists():
        shutil.rmtree(output_dir)
    output_dir.mkdir(parents=True)

    manifest_wheels = []
    checksum_lines = []
    for record in records:
        source = by_name[record["filename"]]
        destination = output_dir / source.name
        shutil.copy2(source, destination)
        actual_sha = sha256_file(destination)
        official_sha = pypi_sha256(record["package"], record["version"], source.name)
        if actual_sha != official_sha:
            raise RuntimeError(
                f"SHA256 mismatch for {source.name}: downloaded={actual_sha}, PyPI={official_sha}"
            )
        manifest_wheels.append({
            **record,
            "sha256": actual_sha,
            "pypi_sha256": official_sha,
            "size_bytes": destination.stat().st_size,
        })
        checksum_lines.append(f"{actual_sha}  {source.name}")

    manifest = {
        "schema_version": 1,
        "source": "https://pypi.org",
        "package_versions": packages,
        "supported_targets": SUPPORTED_TARGETS,
        "wheels": manifest_wheels,
    }
    (output_dir / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (output_dir / "SHA256SUMS").write_text("\n".join(checksum_lines) + "\n", encoding="utf-8")
    (output_dir / "README.md").write_text(
        "# Vendored Tree-sitter wheels\n\n"
        "These prebuilt wheels are vendored for offline C/C++ Code Analysis.\n\n"
        "- Source: pinned PyPI releases; each file is verified against the release's published SHA256.\n"
        "- Supported hosts: Linux x86_64 (glibc 2.17+) and Windows x86_64.\n"
        "- Supported interpreters: CPython 3.10 and 3.12.\n"
        "- Do not replace wheels manually. Update the exact pins and rerun the wheelhouse workflow.\n"
        "- Verify/install offline with \`python scripts/code_analysis/install_tree_sitter.py\`.\n",
        encoding="utf-8",
    )
    print(f"Assembled {len(manifest_wheels)} verified wheels in {output_dir}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-dir", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument(
        "--requirements",
        type=Path,
        default=Path("scripts/code_analysis/requirements-tree-sitter.txt"),
    )
    args = parser.parse_args()
    try:
        assemble(args.input_dir, args.output_dir, args.requirements)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
