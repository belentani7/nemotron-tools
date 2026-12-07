"""Encrypted on-disk store backed by SQLite."""

from __future__ import annotations

import os
import sqlite3
import time
from pathlib import Path
from typing import Optional

from .crypto import derive_key, encrypt, decrypt, SALT_SIZE, InvalidTag


class VaultStore:
    """Key-value store where values are AES-256-GCM encrypted at rest."""

    def __init__(self, path: Path | str, password: str) -> None:
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.salt = self._load_or_create_salt()
        self.key = derive_key(password, self.salt)
        self.conn = sqlite3.connect(str(self.path))
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS secrets (
                name TEXT PRIMARY KEY,
                value_blob BLOB NOT NULL,
                updated_at REAL NOT NULL
            )
            """
        )
        self.conn.commit()

    def _load_or_create_salt(self) -> bytes:
        salt_file = self.path.with_suffix(self.path.suffix + ".salt")
        if salt_file.exists():
            return salt_file.read_bytes()
        salt = os.urandom(SALT_SIZE)
        salt_file.write_bytes(salt)
        return salt

    def set(self, name: str, value: str) -> None:
        blob = encrypt(self.key, value)
        self.conn.execute(
            "INSERT OR REPLACE INTO secrets (name, value_blob, updated_at) VALUES (?, ?, ?)",
            (name, blob, time.time()),
        )
        self.conn.commit()

    def get(self, name: str) -> Optional[str]:
        row = self.conn.execute(
            "SELECT value_blob FROM secrets WHERE name = ?", (name,)
        ).fetchone()
        if row is None:
            return None
        try:
            return decrypt(self.key, row[0])
        except InvalidTag:
            return None

    def delete(self, name: str) -> bool:
        cur = self.conn.execute("DELETE FROM secrets WHERE name = ?", (name,))
        self.conn.commit()
        return cur.rowcount > 0

    def list(self) -> list[str]:
        rows = self.conn.execute("SELECT name FROM secrets ORDER BY name").fetchall()
        return [r[0] for r in rows]

    def close(self) -> None:
        self.conn.commit()
        self.conn.close()


__all__ = ["VaultStore"]
