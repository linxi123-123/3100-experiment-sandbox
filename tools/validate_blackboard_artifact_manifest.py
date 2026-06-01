"""Validate local D-series blackboard artifact manifests."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any

PATH_KEYS = {
    "artifact",
    "artifacts",
    "created_files",
    "file",
    "filename",
    "files",
    "items",
    "manifest",
    "name",
    "outputs",
    "path",
    "relative_path",
    "required_files",
}
COUNT_KEYS = {"artifact_count", "artifacts_count", "created_file_count", "file_count", "required_file_count",
              "total_artifacts", "total_count", "total_files"}
SECRET_PATTERNS = [re.compile(item) for item in (
    r"ghp_[A-Za-z0-9_]{20,}", r"github_pat_[A-Za-z0-9_]{20,}", r"sk-[A-Za-z0-9]{20,}",
    r"-----BEGIN [A-Z ]*PRIVATE KEY-----", r"AKIA[0-9A-Z]{16}",
)]


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest().upper()


def path_like(value: str) -> bool:
    suffixes = (".json", ".md", ".txt", ".diff", ".patch", ".py", ".yml", ".yaml")
    return "/" in value or "\\" in value or value.lower().endswith(suffixes)


def secret_hits(value: Any, loc: str = "$") -> list[dict[str, str]]:
    hits: list[dict[str, str]] = []
    if isinstance(value, dict):
        for key, child in value.items():
            hits.extend(secret_hits(child, f"{loc}.{key}"))
    elif isinstance(value, list):
        for index, child in enumerate(value):
            hits.extend(secret_hits(child, f"{loc}[{index}]"))
    elif isinstance(value, str):
        for pattern in SECRET_PATTERNS:
            if pattern.search(value):
                hits.append({"location": loc, "pattern": pattern.pattern})
    return hits


def dict_entry(value: dict[str, Any]) -> dict[str, Any] | None:
    for key in ("file", "path", "relative_path", "filename", "name", "manifest"):
        item = value.get(key)
        if isinstance(item, str) and item:
            bytes_value = value.get("bytes")
            sha_value = value.get("sha256")
            return {"path": item, "bytes": bytes_value if isinstance(bytes_value, int) else None,
                    "sha256": sha_value if isinstance(sha_value, str) else None}
    return None


def collect_entries(value: Any, parent_key: str = "") -> list[dict[str, Any]]:
    entries: list[dict[str, Any]] = []
    if isinstance(value, dict):
        direct = dict_entry(value)
        if direct:
            entries.append(direct)
        for key, child in value.items():
            key_l = str(key).lower()
            if key_l in PATH_KEYS and isinstance(child, str) and child:
                entries.append({"path": child, "bytes": None, "sha256": None})
            elif key_l in PATH_KEYS or isinstance(child, (dict, list)):
                entries.extend(collect_entries(child, key_l))
    elif isinstance(value, list):
        for child in value:
            if isinstance(child, str) and child and parent_key in PATH_KEYS:
                entries.append({"path": child, "bytes": None, "sha256": None})
            else:
                entries.extend(collect_entries(child, parent_key))
    elif isinstance(value, str) and parent_key in PATH_KEYS and path_like(value):
        entries.append({"path": value, "bytes": None, "sha256": None})
    return dedupe(entries)


def dedupe(entries: list[dict[str, Any]]) -> list[dict[str, Any]]:
    seen: set[str] = set()
    result: list[dict[str, Any]] = []
    for entry in entries:
        path = str(entry.get("path") or "")
        if path and path not in seen:
            seen.add(path)
            result.append(entry)
    return result


def explicit_zero(data: dict[str, Any]) -> bool:
    return any(str(key).lower() in COUNT_KEYS and value == 0 for key, value in data.items())


def validate_manifest(path: Path) -> dict[str, Any]:
    errors: list[str] = []
    if not path.exists():
        return {"manifest": str(path), "passed": False, "errors": ["input path does not exist"]}
    if not path.is_file():
        return {"manifest": str(path), "passed": False, "errors": ["input path is not a file"]}
    try:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        return {"manifest": str(path), "passed": False, "errors": [f"invalid JSON: {exc}"]}
    if not isinstance(data, dict):
        return {"manifest": str(path), "passed": False, "errors": ["manifest root is not an object"]}
    if not data:
        return {"manifest": str(path), "passed": False, "errors": ["manifest object is empty"]}

    secrets = secret_hits(data)
    if secrets:
        errors.append(f"raw secret-like values detected: {len(secrets)}")
    entries = collect_entries(data)
    if not entries and not explicit_zero(data):
        errors.append("no artifact-like or file-like entries detected")

    checked = 0
    for entry in entries:
        ref = Path(str(entry["path"]))
        target = ref if ref.is_absolute() else path.parent / ref
        if not target.exists():
            errors.append(f"referenced file missing: {entry['path']}")
            continue
        if not target.is_file():
            errors.append(f"referenced path is not a file: {entry['path']}")
            continue
        checked += 1
        if target.resolve() == path.resolve():
            continue
        if entry.get("bytes") is not None and target.stat().st_size != entry["bytes"]:
            errors.append(f"byte size mismatch: {entry['path']}")
        if entry.get("sha256") and sha256_file(target) != str(entry["sha256"]).upper():
            errors.append(f"sha256 mismatch: {entry['path']}")

    return {"manifest": str(path), "passed": not errors, "entry_count": len(entries),
            "checked_files": checked, "secret_value_hits": len(secrets), "errors": errors}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate local blackboard artifact manifests.")
    parser.add_argument("manifests", nargs="+", help="Manifest JSON file(s) to validate")
    args = parser.parse_args(argv)
    results = [validate_manifest(Path(item)) for item in args.manifests]
    summary = {"passed": all(item["passed"] for item in results), "manifest_count": len(results), "results": results}
    print(json.dumps(summary, ensure_ascii=False, separators=(",", ":")))
    return 0 if summary["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
