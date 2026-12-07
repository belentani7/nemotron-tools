"""Notes manager: Markdown notes, FTS5 search, [[wiki links]]."""

from __future__ import annotations

import re
import sqlite3
from pathlib import Path
from datetime import datetime, timezone

WIKI_LINK_RE = re.compile(r"\[\[([^\]]+)\]\]")


class NotesDB:
    def __init__(self, path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(str(self.path))
        self.conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL UNIQUE,
                body TEXT NOT NULL,
                created_at REAL NOT NULL,
                updated_at REAL NOT NULL
            );
            CREATE VIRTUAL TABLE IF NOT EXISTS notes_fts USING fts5(title, body, content=notes, content_rowid=id);
            CREATE TRIGGER IF NOT EXISTS notes_ai AFTER INSERT ON notes BEGIN
                INSERT INTO notes_fts(rowid, title, body) VALUES (new.id, new.title, new.body);
            END;
            CREATE TRIGGER IF NOT EXISTS notes_ad AFTER DELETE ON notes BEGIN
                INSERT INTO notes_fts(notes_fts, rowid, title, body) VALUES ('delete', old.id, old.title, old.body);
            END;
            CREATE TRIGGER IF NOT EXISTS notes_au AFTER UPDATE ON notes BEGIN
                INSERT INTO notes_fts(notes_fts, rowid, title, body) VALUES ('delete', old.id, old.title, old.body);
                INSERT INTO notes_fts(rowid, title, body) VALUES (new.id, new.title, new.body);
            END;
            """
        )
        self.conn.commit()

    def upsert(self, title, body):
        now = datetime.now(timezone.utc).timestamp()
        row = self.conn.execute("SELECT id FROM notes WHERE title = ?", (title,)).fetchone()
        if row:
            self.conn.execute("UPDATE notes SET body = ?, updated_at = ? WHERE id = ?", (body, now, row[0]))
            return row[0]
        cur = self.conn.execute(
            "INSERT INTO notes (title, body, created_at, updated_at) VALUES (?, ?, ?, ?)",
            (title, body, now, now),
        )
        self.conn.commit()
        return cur.lastrowid

    def get(self, title):
        row = self.conn.execute("SELECT id, title, body, created_at, updated_at FROM notes WHERE title = ?", (title,)).fetchone()
        if not row:
            return None
        return {"id": row[0], "title": row[1], "body": row[2], "created_at": row[3], "updated_at": row[4]}

    def list_all(self):
        rows = self.conn.execute("SELECT id, title, created_at, updated_at FROM notes ORDER BY updated_at DESC").fetchall()
        return [{"id": r[0], "title": r[1], "created_at": r[2], "updated_at": r[3]} for r in rows]

    def search(self, q):
        rows = self.conn.execute(
            "SELECT n.id, n.title, n.body FROM notes_fts fts JOIN notes n ON n.id = fts.rowid WHERE notes_fts MATCH ? ORDER BY n.rowid DESC", (q,)
        ).fetchall()
        return [{"id": r[0], "title": r[1], "body": r[2]} for r in rows]

    def wiki_links(self, body):
        return sorted(set(WIKI_LINK_RE.findall(body)))

    def close(self):
        self.conn.commit()
        self.conn.close()
