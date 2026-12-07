"""SQLite-backed fingerprint cache so unchanged files are never re-hashed."""

from __future__ import annotations

import sqlite3
import time
from pathlib import Path
from typing import Optional, Tuple


class StateDB:
    """Persistent cache mapping absolute path -> (size, mtime_ns, sha256, updated_at)."""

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


__all__ = ["StateDB"]
