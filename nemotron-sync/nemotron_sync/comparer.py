"""Directory comparison utilities: diff two trees without copying."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional

from .hashing import file_fingerprint
from .engine import scan


@dataclass
class DiffResult:
    only_in_source: list[str] = field(default_factory=list)
    only_in_destination: list[str] = field(default_factory=list)
    different: list[str] = field(default_factory=list)
    identical: list[str] = field(default_factory=list)

    def summary(self) -> dict:
        return {
            "only_in_source": len(self.only_in_source),
            "only_in_destination": len(self.only_in_destination),
            "different": len(self.different),
            "identical": len(self.identical),
        }


def compare(src: Path | str, dst: Path | str, state=None) -> DiffResult:
    """Compare two directory trees and return a DiffResult.

    Uses the optional StateDB to avoid re-hashing unchanged files.
    """
    src_files = scan(src)
    dst_files = scan(dst)

    result = DiffResult()
    all_relpaths = set(src_files) | set(dst_files)

    for relpath in sorted(all_relpaths):
        se = src_files.get(relpath)
        de = dst_files.get(relpath)
        if se is None and de is not None:
            result.only_in_destination.append(relpath)
        elif de is None and se is not None:
            result.only_in_source.append(relpath)
        else:
            assert se is not None and de is not None
            if se.sha256 == de.sha256:
                result.identical.append(relpath)
            else:
                result.different.append(relpath)

    return result


__all__ = ["DiffResult", "compare"]
