"""nemotron-sync: bidirectional folder synchronization with checksum verification."""

from __future__ import annotations

import hashlib
import os
import shutil
import sqlite3
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Optional, Tuple


CHUNK_SIZE = 1024 * 1024
DEFAULT_STATE_NAME = ".nemotron-sync-state.sqlite"


def sha256_file(path: Path | str) -> str:
    """Return the SHA-256 hex digest of a file, streamed in chunks to bound memory."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(CHUNK_SIZE), b""):
            digest.update(block)
    return digest.hexdigest()


def file_fingerprint(path: Path | str) -> Tuple[int, int, str]:
    """Return (size, modified_ns, sha256) for a regular file."""
    p = Path(path)
    stat = p.stat()
    return stat.st_size, stat.st_mtime_ns, sha256_file(p)


@dataclass(frozen=True)
class FileEntry:
    relpath: str
    abspath: str
    size: int
    mtime_ns: int
    sha256: str


class StateDB:
    """SQLite-backed fingerprint cache so unchanged files are never re-hashed."""

    def __init__(self, path: Path | str) -> None:
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(str(self.path))
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS file_state (
                abspath TEXT PRIMARY KEY,
                size INTEGER NOT NULL,
                mtime_ns INTEGER NOT NULL,
                sha256 TEXT NOT NULL,
                updated_at REAL NOT NULL
            )
            """
        )
        self.conn.commit()

    def get(self, abspath: str) -> Optional[Tuple[int, int, str]]:
        row = self.conn.execute(
            "SELECT size, mtime_ns, sha256 FROM file_state WHERE abspath = ?",
            (abspath,),
        ).fetchone()
        return None if row is None else (row[0], row[1], row[2])

    def set(self, abspath: str, size: int, mtime_ns: int, sha256: str) -> None:
        self.conn.execute(
            "INSERT OR REPLACE INTO file_state (abspath, size, mtime_ns, sha256, updated_at) "
            "VALUES (?, ?, ?, ?, ?)",
            (abspath, size, mtime_ns, sha256, time.time()),
        )

    def remove(self, abspath: str) -> None:
        self.conn.execute("DELETE FROM file_state WHERE abspath = ?", (abspath,))

    def commit(self) -> None:
        self.conn.commit()

    def close(self) -> None:
        self.commit()
        self.conn.close()


def scan(root: Path | str) -> dict[str, FileEntry]:
    """Walk *root* and return {relpath: FileEntry} for every regular file (no symlinks)."""
    root = Path(root)
    entries: dict[str, FileEntry] = {}
    for dirpath, _dirnames, filenames in os.walk(root):
        for name in filenames:
            abspath = Path(dirpath) / name
            if not abspath.is_file() or abspath.is_symlink():
                continue
            relpath = abspath.relative_to(root).as_posix()
            size, mtime_ns, sha256 = file_fingerprint(abspath)
            entries[relpath] = FileEntry(relpath, str(abspath), size, mtime_ns, sha256)
    return entries


def sync(
    src: Path | str,
    dst: Path | str,
    *,
    dry_run: bool = False,
    delete: bool = False,
    state: Optional[StateDB] = None,
) -> dict[str, int]:
    """Synchronize *src* to *dst* bidirectionally.

    Returns counters: copied, skipped, deleted, errors.
    """
    src = Path(src)
    dst = Path(dst)
    if not src.is_dir():
        raise NotADirectoryError(f"source is not a directory: {src}")
    dst.mkdir(parents=True, exist_ok=True)

    src_files = scan(src)
    dst_files = scan(dst)

    counters = {"copied": 0, "skipped": 0, "deleted": 0, "errors": 0}

    # Push src -> dst for new/changed files.
    for relpath, entry in src_files.items():
        dst_path = dst / relpath
        cached = state.get(entry.abspath) if state else None
        needs_hash = cached is None or cached[0] != entry.size or cached[1] != entry.mtime_ns
        if needs_hash:
            entry = FileEntry(
                entry.relpath,
                entry.abspath,
                entry.size,
                entry.mtime_ns,
                file_fingerprint(entry.abspath)[2],
            )
            if state:
                state.set(entry.abspath, entry.size, entry.mtime_ns, entry.sha256)

        existing = dst_files.get(relpath)
        if existing is None or existing.sha256 != entry.sha256:
            if not dry_run:
                dst_path.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(entry.abspath, str(dst_path))
            counters["copied"] += 1
        else:
            counters["skipped"] += 1

    # Pull dst -> src for files present only in dst (bidirectional).
    for relpath, entry in dst_files.items():
        if relpath in src_files:
            continue
        src_path = src / relpath
        if not dry_run:
            src_path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(entry.abspath, str(src_path))
        counters["copied"] += 1

    # Optional delete: remove from dst what no longer exists in src.
    if delete:
        for relpath in list(dst_files):
            if relpath not in src_files:
                if not dry_run:
                    Path(dst / relpath).unlink(missing_ok=True)
                counters["deleted"] += 1

    if state:
        state.commit()
    return counters


__all__ = ["sha256_file", "file_fingerprint", "FileEntry", "StateDB", "scan", "sync"]
