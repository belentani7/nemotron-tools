"""Content-addressed chunk storage with optional zlib compression and SQLite index."""

from __future__ import annotations

import hashlib
import os
import sqlite3
import time
import zlib
from pathlib import Path
from typing import Optional

CHUNK_SIZE = 64 * 1024
COMPRESSION_LEVEL = 6


class ChunkStore:
    """Stores chunks addressed by SHA-256 of their (optionally compressed) content."""

    def __init__(self, repo: Path | str) -> None:
        self.repo = Path(repo)
        self.chunks_dir = self.repo / "chunks"
        self.chunks_dir.mkdir(parents=True, exist_ok=True)
        self.index = self.repo / "index.sqlite"
        self.conn = sqlite3.connect(str(self.index))
        self.conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS chunks (
                sha256 TEXT PRIMARY KEY,
                size INTEGER NOT NULL,
                compressed_size INTEGER NOT NULL,
                path TEXT NOT NULL,
                created_at REAL NOT NULL
            );
            CREATE TABLE IF NOT EXISTS snapshots (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE,
                created_at REAL NOT NULL,
                source TEXT NOT NULL,
                file_count INTEGER NOT NULL DEFAULT 0,
                total_bytes INTEGER NOT NULL DEFAULT 0
            );
            CREATE TABLE IF NOT EXISTS files (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                snapshot_id INTEGER NOT NULL,
                relpath TEXT NOT NULL,
                size INTEGER NOT NULL,
                chunk_shas TEXT NOT NULL,
                FOREIGN KEY (snapshot_id) REFERENCES snapshots(id)
            );
            CREATE INDEX IF NOT EXISTS idx_files_snapshot ON files(snapshot_id);
            """
        )
        self.conn.commit()

    def _chunk_path(self, sha: str) -> Path:
        return self.chunks_dir / sha[:2] / sha[2:]

    def has(self, sha: str) -> bool:
        return self._chunk_path(sha).exists()

    def put(self, data: bytes) -> tuple[str, bool]:
        """Store *data* if not already present. Returns (sha256, was_new)."""
        sha = hashlib.sha256(data).hexdigest()
        p = self._chunk_path(sha)
        if not p.exists():
            p.parent.mkdir(parents=True, exist_ok=True)
            compressed = zlib.compress(data, COMPRESSION_LEVEL)
            p.write_bytes(compressed)
            self.conn.execute(
                "INSERT OR IGNORE INTO chunks (sha256, size, compressed_size, path, created_at) VALUES (?, ?, ?, ?, ?)",
                (sha, len(data), len(compressed), str(p), time.time()),
            )
            self.conn.commit()
            return sha, True
        return sha, False

    def get(self, sha: str) -> bytes:
        p = self._chunk_path(sha)
        compressed = p.read_bytes()
        return zlib.decompress(compressed)

    def record_snapshot(self, name: str, source: str) -> int:
        cur = self.conn.execute(
            "INSERT INTO snapshots (name, created_at, source) VALUES (?, ?, ?)",
            (name, time.time(), source),
        )
        self.conn.commit()
        return cur.lastrowid

    def update_snapshot_stats(self, snapshot_id: int, file_count: int, total_bytes: int) -> None:
        self.conn.execute(
            "UPDATE snapshots SET file_count = ?, total_bytes = ? WHERE id = ?",
            (file_count, total_bytes, snapshot_id),
        )
        self.conn.commit()

    def record_file(self, snapshot_id: int, relpath: str, size: int, chunk_shas: list[str]) -> None:
        self.conn.execute(
            "INSERT INTO files (snapshot_id, relpath, size, chunk_shas) VALUES (?, ?, ?, ?)",
            (snapshot_id, relpath, size, "\n".join(chunk_shas)),
        )
        self.conn.commit()

    def list_snapshots(self) -> list[dict]:
        rows = self.conn.execute(
            "SELECT id, name, created_at, source, file_count, total_bytes FROM snapshots ORDER BY created_at DESC"
        ).fetchall()
        return [
            {
                "id": r[0],
                "name": r[1],
                "created_at": r[2],
                "source": r[3],
                "file_count": r[4],
                "total_bytes": r[5],
            }
            for r in rows
        ]

    def get_snapshot(self, name: str) -> Optional[dict]:
        row = self.conn.execute(
            "SELECT id, name, created_at, source, file_count, total_bytes FROM snapshots WHERE name = ?", (name,)
        ).fetchone()
        if row is None:
            return None
        files = self.conn.execute(
            "SELECT relpath, size, chunk_shas FROM files WHERE snapshot_id = ? ORDER BY relpath",
            (row[0],),
        ).fetchall()
        return {
            "id": row[0],
            "name": row[1],
            "created_at": row[2],
            "source": row[3],
            "file_count": row[4],
            "total_bytes": row[5],
            "files": [
                {"relpath": f[0], "size": f[1], "chunk_shas": f[2].split("\n")}
                for f in files
            ],
        }

    def close(self) -> None:
        self.conn.commit()
        self.conn.close()


def iter_chunks(path: Path, size: int = CHUNK_SIZE):
    with open(path, "rb") as handle:
        while True:
            block = handle.read(size)
            if not block:
                break
            yield block


__all__ = ["ChunkStore", "iter_chunks", "CHUNK_SIZE", "COMPRESSION_LEVEL"]
