"""Tokens de descarga unica con expiracion para compartir archivos localmente."""

from __future__ import annotations

import hashlib
import os
import sqlite3
import time
from pathlib import Path


class ShareStore:
    def __init__(self, db):
        self.db = Path(db)
        self.db.parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(str(self.db))
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS shares (
                token TEXT PRIMARY KEY,
                path TEXT NOT NULL,
                created_at REAL NOT NULL,
                ttl INTEGER NOT NULL,
                downloaded INTEGER NOT NULL DEFAULT 0,
                max_downloads INTEGER NOT NULL DEFAULT 1
            )
            """
        )
        self.conn.commit()

    def create(self, path, ttl=3600, max_downloads=1):
        token = hashlib.sha256(os.urandom(32)).hexdigest()[:32]
        self.conn.execute(
            "INSERT INTO shares (token, path, created_at, ttl, max_downloads) VALUES (?, ?, ?, ?, ?)",
            (token, str(Path(path).resolve()), time.time(), ttl, max_downloads),
        )
        self.conn.commit()
        return token

    def claim(self, token):
        row = self.conn.execute(
            "SELECT path, created_at, ttl, downloaded, max_downloads FROM shares WHERE token = ?",
            (token,),
        ).fetchone()
        if not row:
            return None
        path, created_at, ttl, downloaded, max_downloads = row
        if time.time() - created_at > ttl:
            return None
        if downloaded >= max_downloads:
            return None
        self.conn.execute("UPDATE shares SET downloaded = downloaded + 1 WHERE token = ?", (token,))
        self.conn.commit()
        return path

    def close(self):
        self.conn.commit()
        self.conn.close()
