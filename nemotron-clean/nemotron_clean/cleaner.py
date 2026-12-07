"""Limpiador de disco: temporales, duplicados, carpetas vacias, archivos antiguos."""

from __future__ import annotations

import hashlib
import os
import time
from pathlib import Path


def scan_temp(root, patterns=("*.tmp", "*.log", "*~", ".DS_Store")):
    root = Path(root)
    hits = []
    for pat in patterns:
        hits.extend(root.rglob(pat))
    return sorted(hits)


def find_duplicates(root):
    root = Path(root)
    by_hash = {}
    for p in root.rglob("*"):
        if p.is_file():
            h = hashlib.sha256(p.read_bytes()).hexdigest()
            by_hash.setdefault(h, []).append(p)
    return {h: ps for h, ps in by_hash.items() if len(ps) > 1}


def remove_empty_dirs(root):
    root = Path(root)
    removed = 0
    for p in sorted(root.rglob("*"), key=lambda x: len(x.parts), reverse=True):
        if p.is_dir() and not any(p.iterdir()):
            p.rmdir()
            removed += 1
    return removed


def older_than(root, days):
    root = Path(root)
    cutoff = time.time() - days * 86400
    hits = []
    for p in root.rglob("*"):
        if p.is_file() and p.stat().st_mtime < cutoff:
            hits.append(p)
    return hits
