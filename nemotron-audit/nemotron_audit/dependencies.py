"""Dependency analysis: detect exposed secrets in lockfiles and manifests."""

from __future__ import annotations

import json
import re
from pathlib import Path

_TOKEN_RE = re.compile(r"[A-Za-z0-9\-_]{20,}")


def scan_package_json(path: Path) -> list[dict]:
    findings: list[dict] = []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return findings
    for section in ("dependencies", "devDependencies", "peerDependencies", "optionalDependencies"):
        for name, version in (data.get(section) or {}).items():
            if isinstance(version, str) and ("token" in version.lower() or "secret" in version.lower()):
                findings.append(
                    {
                        "rule_id": "suspicious-dependency-version",
                        "severity": "medium",
                        "description": "Dependency version contains possible token/secret",
                        "category": "scm",
                        "file": str(path),
                        "line": 0,
                        "match": f"{name}@{version}",
                        "entropy": 0.0,
                    }
                )
    return findings


def scan_requirements_txt(path: Path) -> list[dict]:
    findings: list[dict] = []
    try:
        lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
    except OSError:
        return findings
    for line_no, line in enumerate(lines, 1):
        if "@" in line and ("token" in line.lower() or "secret" in line.lower()):
            findings.append(
                {
                    "rule_id": "suspicious-requirement",
                    "severity": "medium",
                    "description": "Requirements line contains possible embedded credentials",
                    "category": "package",
                    "file": str(path),
                    "line": line_no,
                    "match": line[:120],
                    "entropy": 0.0,
                }
            )
    return findings


def scan_lockfile(path: Path) -> list[dict]:
    findings: list[dict] = []
    try:
        text = path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return findings
    for line_no, line in enumerate(text.splitlines(), 1):
        for match in _TOKEN_RE.finditer(line):
            token = match.group(0)
            if len(token) >= 32 and any(c.isdigit() for c in token) and any(c.isalpha() for c in token):
                findings.append(
                    {
                        "rule_id": "high-entropy-lockfile-token",
                        "severity": "medium",
                        "description": "High-entropy token in dependency lockfile",
                        "category": "package",
                        "file": str(path),
                        "line": line_no,
                        "match": token[:120],
                        "entropy": round(__import__("math").log2(len(set(token))), 3),
                    }
                )
    return findings


__all__ = ["scan_package_json", "scan_requirements_txt", "scan_lockfile"]
