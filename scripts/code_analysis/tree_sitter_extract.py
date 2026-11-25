#!/usr/bin/env python3
"""Extract bounded C/C++ syntax facts into immutable, source-located JSONL artifacts.

Tree-sitter is a syntax parser, not a compiler or a C++ semantic resolver. This tool
never builds the target repository and never writes into the source checkout.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path, PurePosixPath, PureWindowsPath
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone

VERSION = "0.1.1"
REQUIRED_PARSER_VERSIONS = {"tree-sitter": "0.26.1", "tree-sitter-c": "0.24.2", "tree-sitter-cpp": "0.23.4"}
EXTENSIONS = {".c": "c", ".h": "auto", ".cc": "cpp", ".cpp": "cpp", ".cxx": "cpp",
             ".c++": "cpp", ".hh": "cpp", ".hpp": "cpp", ".hxx": "cpp", ".ipp": "cpp", ".tpp": "cpp", ".inl": "cpp"}
EXCLUDED = {".git", ".venv", "venv", "build", "builds", "out", "dist", "target", "vendor",
            "vendors", "third_party", "external", "generated", "gen", "node_modules", "cmakefiles"}
NAME_TYPES = {"identifier", "field_identifier", "type_identifier", "namespace_identifier", "operator_name",
              "destructor_name", "qualified_identifier", "scoped_identifier"}
SCOPE_TYPES = {"namespace_definition": "namespace", "class_specifier": "class",
               "struct_specifier": "struct", "enum_specifier": "enum"}


def digest(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8", errors="replace")).hexdigest()


def git(root: Path, *args: str) -> str:
    try:
        result = subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True)
    except (FileNotFoundError, subprocess.CalledProcessError) as exc:
        detail = getattr(exc, "stderr", b"").decode("utf-8", errors="replace")
        raise RuntimeError(f"git {' '.join(args)} failed: {detail.strip()}") from exc
    return result.stdout.decode("utf-8", errors="replace")


def verify_checkout(root: Path, expected: str) -> list[str]:
    if len(expected) != 40 or any(c not in "0123456789abcdefABCDEF" for c in expected):
        raise RuntimeError("--source-commit must be a full 40-character SHA")
    top_level = Path(git(root, "rev-parse", "--show-toplevel").strip()).resolve()
    if top_level != root:
        raise RuntimeError("--repo-root must be the Git worktree top-level, not a nested directory")
    actual = git(root, "rev-parse", "HEAD").strip().lower()
    if actual != expected.lower():
        raise RuntimeError(f"source commit mismatch: expected {expected}, found {actual}")
    if git(root, "status", "--porcelain", "--untracked-files=no").strip():
        raise RuntimeError("tracked source worktree is dirty; pin and clean the checkout first")
    return [p for p in git(root, "ls-files", "-z").split("\0") if p]


def load_parsers():
    install_command = "python scripts/code_analysis/install_tree_sitter.py (uses the vendored offline wheelhouse)"
    try:
        from tree_sitter import Language, Parser
        import tree_sitter_c
        import tree_sitter_cpp
    except (ImportError, OSError) as exc:
        raise RuntimeError(
            "Tree-sitter extractor was selected, but its runtime or C/C++ grammar wheel "
            "is missing. Install from the repository wheelhouse with: " + install_command +
            ". The installer uses --no-index; no PyPI access is needed. Ordinary source-first Code Analysis may continue without this optional helper."
        ) from exc
    try:
        installed = {name: importlib.metadata.version(name) for name in REQUIRED_PARSER_VERSIONS}
    except importlib.metadata.PackageNotFoundError as exc:
        raise RuntimeError(
            "Tree-sitter modules are importable but package metadata is missing. Reinstall the pinned "
            "offline wheels with: " + install_command + ". This extractor run cannot proceed until preflight passes."
        ) from exc
    mismatches = {name: {"required": expected, "installed": installed.get(name)}
                  for name, expected in REQUIRED_PARSER_VERSIONS.items()
                  if installed.get(name) != expected}
    if mismatches:
        detail = "; ".join(f"{name}: required {item['required']}, found {item['installed']}"
                           for name, item in sorted(mismatches.items()))
        raise RuntimeError(
            "Unsupported Tree-sitter package versions (" + detail + "). Reinstall the pinned offline "
            "wheels with: " + install_command + ". This extractor run cannot proceed; callers may continue with bounded source inspection."
        )
    try:
        parsers = {"c": Parser(Language(tree_sitter_c.language())),
                   "cpp": Parser(Language(tree_sitter_cpp.language()))}
    except Exception as exc:
        raise RuntimeError(
            "Tree-sitter Runtime/Grammar initialization failed. Reinstall the pinned offline wheels with: "
            + install_command + ". This extractor run cannot proceed until both grammars initialize successfully."
        ) from exc
    versions = {"runtime": installed["tree-sitter"], "c": installed["tree-sitter-c"],
                "cpp": installed["tree-sitter-cpp"]}
    return parsers, versions


def text(node, source: bytes) -> str:
    return source[node.start_byte:node.end_byte].decode("utf-8", errors="replace") if node else ""


def line_range(node) -> str:
    return f"{node.start_point.row + 1}-{node.end_point.row + 1}"


def source_span(node) -> dict:
    """Return an exact Tree-sitter source span (byte offsets and 1-based lines)."""
    return {
        "start_byte": node.start_byte,
        "end_byte": node.end_byte,
        "start_line": node.start_point.row + 1,
        "start_column_byte": node.start_point.column,
        "end_line": node.end_point.row + 1,
        "end_column_byte": node.end_point.column,
    }


def function_identity_signature(node, source: bytes) -> str:
    """Normalize a declarator so an in-file declaration and definition share identity."""
    raw = " ".join(text(node, source).split())
    name = name_of(node, source).split("::")[-1]
    position = raw.rfind(name) if name else -1
    return raw[position:].strip() if position >= 0 else raw


def identity_quality(qualified_name: str) -> str:
    return "weak" if any("(anonymous@" in part for part in qualified_name.split("::")) else "strong"


def name_of(node, source: bytes) -> str:
    if node is None:
        return ""
    if node.type in NAME_TYPES:
        return " ".join(text(node, source).split())
    for field in ("declarator", "name", "function"):
        child = node.child_by_field_name(field)
        if child is not None:
            name = name_of(child, source)
            if name:
                return name
    for child in node.named_children:
        name = name_of(child, source)
        if name:
            return name
    return ""


def qualify(name: str, scopes: list[str]) -> str:
    name = name.strip()
    if name.startswith("::"):
        return name[2:]
    if not name:
        return ""
    if "::" in name:
        prefix = "::".join(scopes)
        if prefix and (name == prefix or name.startswith(prefix + "::")):
            return name
        return "::".join([*scopes, name]) if scopes else name
    return "::".join([*scopes, name]) if scopes else name


def parse_errors(root, limit=50):
    samples, count, stack = [], 0, [root]
    while stack:
        node = stack.pop()
        if node.type == "ERROR" or node.is_missing:
            count += 1
            if len(samples) < limit:
                samples.append({"kind": "missing" if node.is_missing else "error",
                                "line": node.start_point.row + 1, "column": node.start_point.column + 1,
                                "node_type": node.type})
        stack.extend(reversed(node.named_children))
    return count, samples


def choose_tree(hint: str, parsers, source: bytes):
    if hint != "auto":
        tree = parsers[hint].parse(source)
        count, samples = parse_errors(tree.root_node)
        return hint, tree, count, samples
    candidates = []
    for lang in ("cpp", "c"):
        tree = parsers[lang].parse(source)
        count, samples = parse_errors(tree.root_node)
        candidates.append((count, 0 if lang == "cpp" else 1, lang, tree, samples))
    count, _, lang, tree, samples = min(candidates, key=lambda x: (x[0], x[1]))
    return lang, tree, count, samples


def path_match(path: str, patterns: list[str]) -> bool:
    candidate = PurePosixPath(path)
    return any(path == p.strip("/") or path.startswith(p.strip("/") + "/") or candidate.match(p)
               for p in patterns if p.strip("/"))


def select_paths(root: Path, tracked: list[str], includes: list[str], excludes: list[str]):
    selected, skipped = [], []
    for path in tracked:
        posix = path.replace("\\", "/")
        if PurePosixPath(posix).suffix.lower() not in EXTENSIONS:
            continue
        if any(part.lower() in EXCLUDED for part in PurePosixPath(posix).parts) or path_match(posix, excludes):
            skipped.append(posix)
            continue
        if includes and not path_match(posix, includes):
            continue
        file = root / posix
        if file.is_symlink() or not file.is_file():
            skipped.append(posix)
            continue
        selected.append(posix)
    return sorted(selected), sorted(skipped)


class Extractor:
    def __init__(self, repo_id, commit, profiles, build_id, analysis_id, created_at, versions, snapshot_ref):
        self.repo_id, self.commit = repo_id, commit
        self.profiles, self.build_id = sorted(set(profiles)), build_id
        self.analysis_id, self.created_at, self.versions = analysis_id, created_at, versions
        self.snapshot_ref = snapshot_ref
        self.components, self.relations, self.evidence = {}, {}, {}

    def ident(self, kind, canonical):
        return f"{self.repo_id}:{kind}:{digest(canonical)[:20]}"

    def add_evidence(self, path, locator, canonical, lang, artifact, source_node=None):
        span = source_span(source_node) if source_node is not None else None
        span_key = f"{span['start_byte']}:{span['end_byte']}" if span else ""
        eid = self.ident("evidence", f"{self.commit}|{path}|{locator}|{canonical}|{span_key}")
        record = {"evidence_id": eid, "repository_id": self.repo_id, "commit": self.commit,
            "path": path, "locator_type": "line_range", "locator": locator, "evidence_type": "static_analysis",
            "profile_ids": self.profiles, "status": "valid", "checked_at": self.created_at,
            "analysis_snapshot_ref": self.snapshot_ref, "analysis_method": "tree_sitter_assisted",
            "parser_id": "tree-sitter", "parser_version": self.versions["runtime"],
            "grammar_id": f"tree-sitter-{lang}", "grammar_version": self.versions[lang],
            "extractor_version": VERSION, "build_configuration_id": self.build_id, "analysis_artifact_ref": artifact}
        if span is not None:
            record["source_span"] = span
        self.evidence[eid] = record
        return eid

    def relation(self, typ, source_id, target_id, path, locator, canonical, status, lang, notes=None, source_node=None):
        span = source_span(source_node) if source_node is not None else None
        site_key = f"{span['start_byte']}:{span['end_byte']}" if span else locator
        rid = self.ident("relation", f"{self.commit}|{path}|{canonical}|{site_key}")
        eid = self.add_evidence(path, locator, canonical, lang, None, source_node)
        source_locator = {"path": path, "locator_type": "line_range", "locator": locator}
        if span is not None:
            source_locator.update(span)
        self.relations[rid] = {"relation_id": rid, "repository_id": self.repo_id, "source_commit": self.commit,
            "from_id": source_id, "relation_type": typ, "to_id": target_id,
            "source_locators": [source_locator],
            "resolution_status": status,
            "verification_status": "verified" if status in ("resolved", "external") else "unknown",
            "profile_ids": self.profiles, "build_configuration_id": self.build_id,
            "analysis_snapshot_ref": self.snapshot_ref, "evidence_ids": [eid], "limitations": [], "notes": notes or {}}

    def component(self, path, node, kind, name, scopes, parent_id, lang, signature=None,
                  relation_type="defines", identity_signature=None):
        qname = qualify(name, scopes)
        if not qname:
            return parent_id
        locator = line_range(node)
        canonical_signature = identity_signature if identity_signature is not None else signature
        canonical = "|".join((kind, path, qname, " ".join((canonical_signature or "").split())))
        cid = self.ident("component", canonical)
        eid = self.add_evidence(path, locator, canonical, lang, None, node)
        record = {"component_id": cid, "repository_id": self.repo_id, "source_commit": self.commit,
            "kind": kind, "qualified_name": qname, "signature": " ".join(signature.split()) if signature else None,
            "path": path, "start_line": node.start_point.row + 1, "end_line": node.end_point.row + 1,
            "identity_quality": identity_quality(qname),
            "parent_component_id": parent_id, "profile_ids": self.profiles,
            "build_configuration_id": self.build_id, "language": lang,
            "analysis_snapshot_ref": self.snapshot_ref, "evidence_ids": [eid]}
        if cid in self.components:
            old = self.components[cid]
            old["start_line"] = min(old["start_line"], record["start_line"])
            old["end_line"] = max(old["end_line"], record["end_line"])
            old["evidence_ids"] = sorted(set(old["evidence_ids"] + [eid]))
            if relation_type == "defines" and record["signature"]:
                old["signature"] = record["signature"]
        else:
            self.components[cid] = record
        file_id = self.ident("file", path)
        if parent_id != file_id:
            self.relation("contains", parent_id, cid, path, locator, canonical + "|contains", "resolved", lang,
                          source_node=node)
        self.relation(relation_type, file_id, cid, path, locator, canonical + "|" + relation_type, "resolved", lang,
                      source_node=node)
        return cid

    def walk(self, node, source, path, lang, scopes, parent_id, caller_id):
        next_scopes, next_parent, next_caller = scopes, parent_id, caller_id
        if node.type in SCOPE_TYPES:
            kind = SCOPE_TYPES[node.type]
            name = text(node.child_by_field_name("name"), source).strip() or f"(anonymous@{node.start_point.row + 1})"
            next_parent = self.component(path, node, kind, name, scopes, parent_id, lang, name)
            next_scopes = [*scopes, name]
        elif node.type == "function_definition":
            decl = node.child_by_field_name("declarator")
            name = name_of(decl, source)
            if name:
                parent_kind = self.components.get(parent_id, {}).get("kind")
                kind = "method" if parent_kind in ("class", "struct") or "::" in name else "function"
                body = node.child_by_field_name("body")
                signature = source[node.start_byte:(body.start_byte if body else node.end_byte)].decode("utf-8", errors="replace").strip().rstrip(";")
                next_caller = self.component(path, node, kind, name, scopes, parent_id, lang, signature,
                    relation_type="defines", identity_signature=function_identity_signature(decl, source))
                next_parent = next_caller
        elif node.type in ("declaration", "field_declaration") and caller_id is None:
            for child in node.named_children:
                if child.type == "function_declarator":
                    name = name_of(child, source)
                    if name:
                        parent_kind = self.components.get(parent_id, {}).get("kind")
                        kind = "method" if parent_kind in ("class", "struct") or "::" in name else "function"
                        self.component(path, node, kind, name, scopes, parent_id, lang,
                            text(node, source).rstrip(";"), relation_type="declares",
                            identity_signature=function_identity_signature(child, source))
        elif node.type in ("alias_declaration", "type_definition"):
            name = name_of(node.child_by_field_name("name") or node.child_by_field_name("declarator"), source)
            if name:
                self.component(path, node, "type_alias", name, scopes, parent_id, lang, text(node, source))
        elif node.type == "preproc_include":
            spelling = text(node.child_by_field_name("path"), source).strip() or text(node, source).strip()
            target = "unresolved:include:" + digest(spelling)[:16]
            self.relation("includes", self.ident("file", path), target, path, line_range(node),
                          "include|" + spelling, "unresolved", lang,
                          {"include_spelling": spelling,
                           "target_resolution": "unresolved_without_build_include_paths"}, source_node=node)
        elif node.type == "call_expression":
            callee = " ".join(text(node.child_by_field_name("function"), source).split()) or "<unknown>"
            caller = caller_id or self.ident("file", path)
            target = "unresolved:call:" + digest(callee)[:16]
            self.relation("calls", caller, target, path, line_range(node), f"call|{caller}|{callee}",
                          "unresolved", lang, {"callee_expression": callee,
                          "resolution_note": "Syntax only; semantic target resolution is not performed."},
                          source_node=node)
        for child in node.named_children:
            self.walk(child, source, path, lang, next_scopes, next_parent, next_caller)

    def parse_file(self, path, source, hint, parsers):
        lang, tree, error_count, samples = choose_tree(hint, parsers, source)
        file_id = self.ident("file", path)
        lines = max(1, source.count(b"\n") + (not source.endswith(b"\n")))
        eid = self.add_evidence(path, f"1-{lines}", "file|" + path, lang, None)
        self.components[file_id] = {"component_id": file_id, "repository_id": self.repo_id,
            "source_commit": self.commit, "kind": "file", "qualified_name": path, "signature": None,
            "path": path, "start_line": 1, "end_line": lines, "identity_quality": "strong",
            "parent_component_id": None, "profile_ids": self.profiles, "build_configuration_id": self.build_id,
            "language": lang, "analysis_snapshot_ref": self.snapshot_ref, "evidence_ids": [eid]}
        self.walk(tree.root_node, source, path, lang, [], file_id, None)
        return {"path": path, "language_hint": hint, "language_selected": lang, "bytes": len(source),
                "lines": lines, "parse_error_count": error_count, "parse_error_samples": samples}


def write_jsonl(path: Path, records: list[dict]):
    h = hashlib.sha256()
    with path.open("wb") as f:
        for record in records:
            line = (json.dumps(record, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode()
            f.write(line)
            h.update(line)
    return h.hexdigest()


def run(args):
    root = args.repo_root.resolve()
    if not root.is_dir():
        raise RuntimeError(f"repository root not found: {root}")
    tracked = verify_checkout(root, args.source_commit)
    out = args.output_dir.resolve()
    if out == root or root in out.parents:
        raise RuntimeError("output directory must be outside the read-only source repository")
    if out.exists():
        if not out.is_dir():
            raise RuntimeError(f"output path exists and is not a directory: {out}")
        if any(out.iterdir()):
            raise RuntimeError(f"output directory is not empty; analysis snapshots are immutable: {out}")
    snapshot_ref_raw = str(args.snapshot_ref).replace("\\", "/").strip()
    snapshot_ref = PurePosixPath(snapshot_ref_raw)
    if (not snapshot_ref_raw or snapshot_ref.is_absolute() or PureWindowsPath(snapshot_ref_raw).is_absolute()
            or ".." in snapshot_ref.parts or snapshot_ref.name not in ("snapshot.yaml", "snapshot.yml")):
        raise RuntimeError("--snapshot-ref must be a candidate-relative snapshot.yaml path without '..'")
    parsers, versions = load_parsers()
    selected, excluded = select_paths(root, tracked, args.include, args.exclude)
    scope = {"included_paths": args.include or ["all tracked C/C++ files outside default exclusions"],
             "excluded_paths": sorted(set(args.exclude + ["**/" + x + "/**" for x in EXCLUDED]))}
    created = args.created_at or datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
    limits = {"max_file_bytes": args.max_file_bytes, "max_total_bytes": args.max_total_bytes,
              "max_files": args.max_files}
    analysis_id = args.analysis_id or "tree-sitter-" + digest(json.dumps(
        [args.repository_id, args.source_commit.lower(), scope, sorted(set(args.profile)), args.build_configuration_id,
         limits, versions, VERSION], sort_keys=True))[:16]
    ex = Extractor(args.repository_id, args.source_commit.lower(), args.profile, args.build_configuration_id,
                   analysis_id, created, versions, str(snapshot_ref))
    inspected, skipped, diagnostics = [], [], []
    total = 0
    for path in selected:
        size = (root / path).stat().st_size
        if size > args.max_file_bytes or total + size > args.max_total_bytes or len(inspected) >= args.max_files:
            skipped.append({"path": path, "bytes": size, "reason": "file_size_total_size_or_file_count_limit"})
            continue
        source = (root / path).read_bytes()
        total += len(source)
        result = ex.parse_file(path, source, EXTENSIONS[PurePosixPath(path).suffix.lower()], parsers)
        inspected.append(result)
        if result["parse_error_count"]:
            diagnostics.append({"path": path, "parse_error_count": result["parse_error_count"],
                                "samples": result["parse_error_samples"]})
    if verify_checkout(root, args.source_commit) != tracked:
        raise RuntimeError("tracked source inventory changed during extraction; discard this run and retry")
    components = sorted(ex.components.values(), key=lambda x: (x["path"], x["start_line"], x["kind"], x["qualified_name"]))
    relations = sorted(ex.relations.values(), key=lambda x: (x["source_locators"][0]["path"], x["source_locators"][0]["locator"],
                        x["source_locators"][0].get("start_byte", -1), x["relation_type"], x["from_id"], x["to_id"]))
    artifact_dir = snapshot_ref.parent / "tree-sitter"
    for i, item in enumerate(components, 1):
        locator = f"{artifact_dir / 'components.jsonl'}#L{i}"
        item["parser_artifact_locator"] = locator
        for eid in item["evidence_ids"]:
            ex.evidence[eid]["analysis_artifact_ref"] = locator
    for i, item in enumerate(relations, 1):
        locator = f"{artifact_dir / 'relations.jsonl'}#L{i}"
        item["parser_artifact_locator"] = locator
        for eid in item["evidence_ids"]:
            ex.evidence[eid]["analysis_artifact_ref"] = locator
    evidence = sorted(ex.evidence.values(), key=lambda x: (x["path"], x["locator"],
                       x.get("source_span", {}).get("start_byte", -1), x["evidence_id"]))
    errors = sum(x["parse_error_count"] for x in inspected)
    partial = not inspected or bool(skipped) or bool(errors)
    diagnostic_doc = {"schema_version": 1, "files": inspected, "files_excluded": len(excluded),
        "files_skipped_by_limits": skipped, "total_source_bytes": total, "parse_error_count": errors,
        "diagnostics": diagnostics,
        "limitations": ["Syntax parsing only; target compiler and compile_commands.json are not executed.",
          "Preprocessor branches, target macros, include search paths, and platform build variants are not resolved.",
          "Call expressions remain unresolved; C++ overloads, types, virtual dispatch, callbacks, and function pointers are not semantically resolved.",
          "No CFG, runtime sequence, data-flow graph, or complete call graph is inferred."]}
    diagnostic_bytes = (json.dumps(diagnostic_doc, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode("utf-8")
    manifest = {"schema_version": 1, "analysis_id": analysis_id, "analysis_snapshot_ref": str(snapshot_ref),
        "analysis_method": "tree_sitter_assisted", "repository_id": args.repository_id,
        "source_commit": args.source_commit.lower(), "created_at": created,
        "execution_status": "COMPLETED", "coverage_status": "partial" if partial else "complete", "scope": scope,
        "profile_ids": sorted(set(args.profile)), "build_configuration_id": args.build_configuration_id,
        "compile_commands_digest": None, "limits": limits, "parser": {"id": "tree-sitter", "runtime_version": versions["runtime"],
          "extractor_version": VERSION, "grammars": {"c": versions["c"], "cpp": versions["cpp"]},
          "execution_status": "PARTIAL" if partial else "COMPLETED",
          "header_policy": ".h is parsed as C and C++; choose fewer syntax errors, tie-break to C++",
          "compile_configuration_applied": False, "semantic_resolution": False},
        "coverage": {"files_discovered": len(selected), "files_inspected": len(inspected),
          "files_excluded": len(excluded), "files_skipped_by_limits": len(skipped),
          "components_extracted": len(components), "relations_extracted": len(relations),
          "evidence_records": len(evidence), "parse_error_count": errors,
          "inventory_policy": "syntax-extracted, non-exhaustive, semantically unresolved"},
        "artifacts": {}, "limitations": diagnostic_doc["limitations"]}
    out.parent.mkdir(parents=True, exist_ok=True)
    staging = Path(tempfile.mkdtemp(prefix=f".{out.name}.tmp-", dir=out.parent))
    try:
        artifacts = {}
        for name, records in (("components.jsonl", components), ("relations.jsonl", relations), ("evidence.jsonl", evidence)):
            artifacts[name] = {"sha256": write_jsonl(staging / name, records), "records": len(records)}
        (staging / "diagnostics.json").write_bytes(diagnostic_bytes)
        artifacts["diagnostics.json"] = {"sha256": hashlib.sha256(diagnostic_bytes).hexdigest(), "records": 1}
        manifest["artifacts"] = artifacts
        (staging / "manifest.json").write_text(
            json.dumps(manifest, ensure_ascii=False, sort_keys=True, indent=2) + "\n", encoding="utf-8")
        if out.exists():
            out.rmdir()
        os.replace(staging, out)
    except BaseException:
        shutil.rmtree(staging, ignore_errors=True)
        raise
    return manifest

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--repo-root", type=Path, required=True)
    p.add_argument("--repository-id", required=True)
    p.add_argument("--source-commit", required=True)
    p.add_argument("--output-dir", type=Path, required=True)
    p.add_argument("--snapshot-ref", required=True,
                   help="candidate-relative path to the immutable Code Analysis Snapshot YAML")
    p.add_argument("--analysis-id")
    p.add_argument("--created-at")
    p.add_argument("--profile", action="append", default=[])
    p.add_argument("--build-configuration-id")
    p.add_argument("--include", action="append", default=[])
    p.add_argument("--exclude", action="append", default=[])
    p.add_argument("--max-file-bytes", type=int, default=4 * 1024 * 1024)
    p.add_argument("--max-total-bytes", type=int, default=512 * 1024 * 1024)
    p.add_argument("--max-files", type=int, default=50000)
    args = p.parse_args(argv)
    if not args.repository_id.strip():
        p.error("--repository-id must be non-empty")
    if min(args.max_file_bytes, args.max_total_bytes, args.max_files) <= 0:
        p.error("parser limits must be positive")
    try:
        result = run(args)
    except (RuntimeError, OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(json.dumps({"analysis_id": result["analysis_id"], "coverage_status": result["coverage_status"],
        "files_inspected": result["coverage"]["files_inspected"],
        "components_extracted": result["coverage"]["components_extracted"],
        "relations_extracted": result["coverage"]["relations_extracted"],
        "output_dir": str(args.output_dir.resolve())}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
