"""Filesystem walking, entropy analysis, and pattern matching against detection rules."""

from __future__ import annotations

import math
import re
from pathlib import Path

from .rules import MAX_FILE_BYTES, RULES, SKIP_DIRS, SKIP_FILES, _compiled_rules


def shannon_entropy(data: str) -> float:
    """Return Shannon entropy (bits per character) of *data*."""
    if not data:
        return 0.0
    freq: dict[str, int] = {}
    for ch in data:
        freq[ch] = freq.get(ch, 0) + 1
    length = len(data)
    return -sum((count / length) * math.log2(count / length) for count in freq.values())


def scan_text(content: str, compiled_rules: list[tuple[str, re.Pattern[str], str, str, str]]) -> list[dict]:
    findings: list[dict] = []
    for line_no, line in enumerate(content.splitlines(), start=1):
        for rule_id, pattern, severity, desc, category in compiled_rules:
            for match in pattern.finditer(line):
                findings.append(
                    {
                        "rule_id": rule_id,
                        "severity": severity,
                        "description": desc,
                        "category": category,
                        "line": line_no,
                        "match": match.group(0)[:160],
                        "entropy": round(shannon_entropy(match.group(0)), 3),
                    }
                )
    return findings


def scan_file(path: Path, compiled_rules: list[tuple[str, re.Pattern[str], str, str, str]]) -> list[dict]:
    try:
        if path.stat().st_size > MAX_FILE_BYTES:
            return []
        text = path.read_text(encoding="utf-8", errors="ignore")
    except (OSError, UnicodeError):
        return []
    findings = scan_text(text, compiled_rules)
    for finding in findings:
        finding["file"] = str(path)
    return findings


def walk(root: Path) -> list[Path]:
    files: list[Path] = []
    for dirpath, dirnames, filenames in root.walk():
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            if name in SKIP_FILES:
                continue
            files.append(Path(dirpath) / name)
    return sorted(files)


__all__ = ["_compiled_rules", "shannon_entropy", "scan_text", "scan_file", "walk"]
