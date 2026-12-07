"""Content hashing utilities used to detect real file changes."""

from __future__ import annotations

import hashlib
from pathlib import Path

CHUNK_SIZE = 1024 * 1024


def sha256_file(path: Path | str) -> str:
    """Return the SHA-256 hex digest of a file, streamed in chunks."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(CHUNK_SIZE), b""):
            digest.update(block)
    return digest.hexdigest()


def file_fingerprint(path: Path | str) -> tuple[int, int, str]:
    """Return (size, modified_ns, sha256) for a file."""
    p = Path(path)
    stat = p.stat()
    return stat.st_size, stat.st_mtime_ns, sha256_file(p)


__all__ = ["sha256_file", "file_fingerprint", "CHUNK_SIZE"]
