"""Servidor HTTP mock con record/replay."""

from __future__ import annotations

import json
import sqlite3
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from datetime import datetime


class MockStore:
    def __init__(self, db):
        self.db = Path(db)
        self.db.parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(str(self.db), check_same_thread=False)
        self.conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS mocks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                method TEXT NOT NULL,
                path TEXT NOT NULL,
                status INTEGER NOT NULL,
                body TEXT NOT NULL,
                headers TEXT NOT NULL,
                created_at REAL NOT NULL
            );
            CREATE TABLE IF NOT EXISTS records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                method TEXT NOT NULL,
                path TEXT NOT NULL,
                body TEXT NOT NULL,
                headers TEXT NOT NULL,
                created_at REAL NOT NULL
            );
            """
        )
        self.conn.commit()

    def add_mock(self, method, path, status, body, headers):
        self.conn.execute(
            "INSERT INTO mocks (method, path, status, body, headers, created_at) VALUES (?, ?, ?, ?, ?, ?)",
            (method, path, status, body, json.dumps(headers), datetime.now().timestamp()),
        )
        self.conn.commit()

    def find_mock(self, method, path):
        row = self.conn.execute(
            "SELECT status, body, headers FROM mocks WHERE method = ? AND path = ? ORDER BY created_at DESC LIMIT 1",
            (method, path),
        ).fetchone()
        if not row:
            return None
        return {"status": row[0], "body": row[1], "headers": json.loads(row[2])}

    def record(self, method, path, body, headers):
        self.conn.execute(
            "INSERT INTO records (method, path, body, headers, created_at) VALUES (?, ?, ?, ?, ?)",
            (method, path, body, json.dumps(headers), datetime.now().timestamp()),
        )
        self.conn.commit()

    def close(self):
        self.conn.commit()
        self.conn.close()


class Handler(BaseHTTPRequestHandler):
    store = None

    def _reply(self, method, path, body, headers):
        mock = self.store.find_mock(method, path)
        self.store.record(method, path, body.decode(errors="ignore"), dict(headers))
        if mock is None:
            self.send_response(404)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(b'{"error":"no mock"}')
            return
        self.send_response(mock["status"])
        for k, v in mock["headers"].items():
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(mock["body"].encode())

    def do_GET(self):
        self._reply("GET", self.path, b"", self.headers)

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length)
        self._reply("POST", self.path, body, self.headers)

    def log_message(self, *args):
        pass


def run(host, port, db):
    store = MockStore(db)
    Handler.store = store
    server = ThreadingHTTPServer((host, port), Handler)
    print(f"nemotron-mock on http://{host}:{port} (db {db})")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
        store.close()
