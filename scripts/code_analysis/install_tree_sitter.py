#!/usr/bin/env python3
"""Install the pinned Tree-sitter packages from the repository's offline wheelhouse."""
from __future__ import annotations

import argparse
import hashlib
import importlib.metadata
import json
import platform
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REQUIREMENTS = ROOT / "scripts" / "code_analysis" / "requirements-tree-sitter.txt"
WHEELHOUSE = ROOT / "scripts" / "code_analysis" / "wheelhouse"
EXPECTED_VERSIONS = {
    "tree-sitter": "0.26.1",
    "tree-sitter-c": "0.24.2",
    "tree-sitter-cpp": "0.23.4",
}
SUPPORTED_TARGETS = [
    {"os": "linux", "architecture": "x86_64", "python": "3.10"},
    {"os": "linux", "architecture": "x86_64", "python": "3.12"},
    {"os": "windows", "architecture": "x86_64", "python": "3.10"},
    {"os": "windows", "architecture": "x86_64", "python": "3.12"},
]


def detect_target(
    platform_name: str | None = None,
    machine: str | None = None,
    python_version: str | None = None,
) -> dict[str, str]:
    platform_name = platform_name or sys.platform
    machine = (machine or platform.machine()).lower()
    python_version = python_version or f"{sys.version_info.major}.{sys.version_info.minor}"
    if machine not in ("x86_64", "amd64"):
        raise RuntimeError(f"Unsupported CPU architecture: {machine}; wheelhouse supports x86_64 only.")
    if platform_name == "win32":
        os_name = "windows"
    elif platform_name.startswith("linux"):
        os_name = "linux"
    else:
        raise RuntimeError(f"Unsupported operating system: {platform_name}; wheelhouse supports Linux/Windows.")
    target = {"os": os_name, "architecture": "x86_64", "python": python_version}
    if target not in SUPPORTED_TARGETS:
        raise RuntimeError(
            f"Unsupported runtime target: {target}; supported targets are Linux/Windows x86_64 "
            "with CPython 3.10 or 3.12."
        )
    return target


def read_pinned_requirements(path: Path = REQUIREMENTS) -> dict[str, str]:
    packages: dict[str, str] = {}
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.split("#", 1)[0].strip()
        if not line:
            continue
        if "==" not in line:
            raise RuntimeError(f"Expected an exact package pin in {path}: {line}")
        name, version = line.split("==", 1)
        packages[name.lower().replace("_", "-")] = version
    if packages != EXPECTED_VERSIONS:
        raise RuntimeError(f"Requirements do not match the supported wheelhouse pins: {packages!r}")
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


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify_wheelhouse(wheelhouse: Path, target: dict[str, str]) -> dict:
    manifest_path = wheelhouse / "manifest.json"
    sums_path = wheelhouse / "SHA256SUMS"
    if not manifest_path.is_file() or not sums_path.is_file():
        raise RuntimeError(
            f"Vendored wheelhouse is incomplete: expected {manifest_path.name} and {sums_path.name}."
        )
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise RuntimeError(f"Cannot read wheelhouse manifest: {exc}") from exc
    if manifest.get("schema_version") != 1:
        raise RuntimeError("Unsupported wheelhouse manifest schema.")
    if manifest.get("source") != "https://pypi.org":
        raise RuntimeError("Wheelhouse provenance must identify the official PyPI source.")
    if manifest.get("package_versions") != EXPECTED_VERSIONS:
        raise RuntimeError("Wheelhouse package versions do not match the pinned requirements.")
    if manifest.get("supported_targets") != SUPPORTED_TARGETS:
        raise RuntimeError("Wheelhouse supported-target metadata is missing or inconsistent.")
    if target not in manifest["supported_targets"]:
        raise RuntimeError(f"Wheelhouse does not support this host: {target!r}")

    wheels = manifest.get("wheels")
    if not isinstance(wheels, list) or len(wheels) != 8:
        raise RuntimeError("Wheelhouse must contain exactly 8 verified wheel files.")
    entries: dict[str, dict] = {}
    for item in wheels:
        filename = item.get("filename", "")
        if not filename or Path(filename).name != filename or not filename.endswith(".whl"):
            raise RuntimeError(f"Invalid wheelhouse filename: {filename!r}")
        if filename in entries:
            raise RuntimeError(f"Duplicate wheelhouse manifest entry: {filename}")
        distribution, version, python_tag, abi_tag, platform_tag = parse_wheel_filename(filename)
        if distribution != item.get("package") or version != item.get("version"):
            raise RuntimeError(f"Wheel metadata does not match its filename: {filename}")
        if version != EXPECTED_VERSIONS.get(distribution):
            raise RuntimeError(f"Unexpected package version in wheelhouse: {filename}")
        if item.get("python_tag") != python_tag or item.get("abi_tag") != abi_tag:
            raise RuntimeError(f"Wheel tag metadata mismatch: {filename}")
        if item.get("platform_tag") != platform_tag:
            raise RuntimeError(f"Wheel platform metadata mismatch: {filename}")
        if item.get("sha256") != item.get("pypi_sha256"):
            raise RuntimeError(f"Wheel SHA256 is not bound to PyPI metadata: {filename}")
        wheel_path = wheelhouse / filename
        if not wheel_path.is_file():
            raise RuntimeError(f"Missing vendored wheel: {filename}")
        if wheel_path.stat().st_size != item.get("size_bytes"):
            raise RuntimeError(f"Wheel size mismatch: {filename}")
        if sha256_file(wheel_path) != item.get("sha256"):
            raise RuntimeError(f"Wheel SHA256 mismatch: {filename}")
        if item.get("os") != wheel_os(platform_tag):
            raise RuntimeError(f"Wheel OS metadata does not match its platform tag: {filename}")
        entries[filename] = item

    expected_counts = {"tree-sitter": 4, "tree-sitter-c": 2, "tree-sitter-cpp": 2}
    actual_counts = {
        package: sum(item["package"] == package for item in entries.values())
        for package in EXPECTED_VERSIONS
    }
    if actual_counts != expected_counts:
        raise RuntimeError(f"Wheelhouse package coverage mismatch: {actual_counts!r}")
    for os_name in ("linux", "windows"):
        for runtime_tag in ("cp310", "cp312"):
            if not any(
                item["package"] == "tree-sitter" and item["os"] == os_name
                and item["python_tag"] == runtime_tag and item["abi_tag"] == runtime_tag
                for item in entries.values()
            ):
                raise RuntimeError(f"Missing {os_name} {runtime_tag} Tree-sitter runtime wheel.")
        for package, python_tag in (("tree-sitter-c", "cp310"), ("tree-sitter-cpp", "cp39")):
            if not any(
                item["package"] == package and item["os"] == os_name
                and item["python_tag"] == python_tag and item["abi_tag"] == "abi3"
                for item in entries.values()
            ):
                raise RuntimeError(f"Missing {os_name} {package} grammar wheel.")

    actual_wheels = {path.name for path in wheelhouse.glob("*.whl")}
    if actual_wheels != set(entries):
        raise RuntimeError("Wheelhouse contains unlisted or missing .whl files.")

    expected_sums = "".join(
        f"{item['sha256']}  {filename}\n" for filename, item in sorted(entries.items())
    )
    if sums_path.read_text(encoding="utf-8") != expected_sums:
        raise RuntimeError("SHA256SUMS does not match the wheelhouse manifest.")

    os_name = target["os"]
    py_tag = "cp" + target["python"].replace(".", "")
    def has_wheel(package: str, expected_python_tag: str, expected_abi_tag: str) -> bool:
        return any(
            item["package"] == package
            and item["os"] == os_name
            and item["python_tag"] == expected_python_tag
            and item["abi_tag"] == expected_abi_tag
            for item in entries.values()
        )

    if not has_wheel("tree-sitter", py_tag, py_tag):
        raise RuntimeError(f"Missing Tree-sitter runtime wheel for {target!r}.")
    if not has_wheel("tree-sitter-c", "cp310", "abi3"):
        raise RuntimeError(f"Missing Tree-sitter C grammar wheel for {target!r}.")
    if not has_wheel("tree-sitter-cpp", "cp39", "abi3"):
        raise RuntimeError(f"Missing Tree-sitter C++ grammar wheel for {target!r}.")
    return manifest


def installed_versions() -> dict[str, str]:
    versions = {}
    for package in EXPECTED_VERSIONS:
        try:
            versions[package] = importlib.metadata.version(package)
        except importlib.metadata.PackageNotFoundError:
            return {}
    return versions


def load_and_verify_parsers() -> None:
    sys.path.insert(0, str(ROOT / "scripts" / "code_analysis"))
    try:
        import tree_sitter_extract
        tree_sitter_extract.load_parsers()
    except Exception as exc:
        raise RuntimeError(f"Tree-sitter parser verification failed after installation: {exc}") from exc


def install_tree_sitter(
    root: Path = ROOT,
    allow_pypi: bool = False,
    target: dict[str, str] | None = None,
) -> str:
    requirements = root / "scripts" / "code_analysis" / "requirements-tree-sitter.txt"
    wheelhouse = root / "scripts" / "code_analysis" / "wheelhouse"
    if read_pinned_requirements(requirements) != EXPECTED_VERSIONS:
        raise RuntimeError("Pinned Tree-sitter requirements changed unexpectedly.")

    target = target or detect_target()
    if wheelhouse.exists():
        verify_wheelhouse(wheelhouse, target)
    if installed_versions() == EXPECTED_VERSIONS:
        load_and_verify_parsers()
        print("Pinned Tree-sitter packages are already installed and verified.")
        return "already-installed"

    if wheelhouse.exists():
        command = [
            sys.executable, "-m", "pip", "install", "--disable-pip-version-check",
            "--no-index", "--find-links", str(wheelhouse), "--only-binary=:all:",
            "-r", str(requirements),
        ]
        mode = "offline"
    elif allow_pypi:
        print("WARNING: vendored wheelhouse is absent; CI is using the pinned PyPI wheels.")
        command = [
            sys.executable, "-m", "pip", "install", "--disable-pip-version-check",
            "--only-binary=:all:", "-r", str(requirements),
        ]
        mode = "pypi"
    else:
        raise RuntimeError(
            "Vendored Tree-sitter wheelhouse is missing. This installer never downloads packages. "
            "Restore scripts/code_analysis/wheelhouse from the repository or use the CI-only "
            "--allow-pypi option on an internet-connected build host."
        )

    subprocess.run(command, check=True)
    if installed_versions() != EXPECTED_VERSIONS:
        raise RuntimeError("Installed Tree-sitter package versions do not match the pinned requirements.")
    load_and_verify_parsers()
    print(f"Tree-sitter packages installed and verified using {mode} mode.")
    return mode


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--allow-pypi",
        action="store_true",
        help="CI-only: allow PyPI when the vendored wheelhouse is absent. Never use for offline setup.",
    )
    args = parser.parse_args()
    try:
        install_tree_sitter(allow_pypi=args.allow_pypi)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
