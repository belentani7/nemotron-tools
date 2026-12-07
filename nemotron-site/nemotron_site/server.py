"""HTTP dev server with polling-based live reload."""

from __future__ import annotations

import http.server
import os
import socketserver
import threading
import time
from pathlib import Path


class ReloadHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, directory: str, **kwargs):
        self._directory = directory
        super().__init__(*args, directory=directory, **kwargs)

    def end_headers(self):
        self.send_header("Cache-Control", "no-cache, no-store, must-revalidate")
        self.send_header("Pragma", "no-cache")
        self.send_header("Expires", "0")
        super().end_headers()


class DevServer:
    def __init__(self, directory: Path, port: int, poll_interval: float = 1.0):
        self.directory = directory
        self.port = port
        self.poll_interval = poll_interval
        self._mtimes: dict[str, int] = {}
        self._reload = False
        self._stop = threading.Event()
        self._thread: threading.Thread | None = None

    def _snapshot(self) -> dict[str, int]:
        mtimes: dict[str, int] = {}
        for dirpath, _dirs, files in os.walk(self.directory):
            for name in files:
                p = Path(dirpath) / name
                try:
                    mtimes[str(p)] = int(p.stat().st_mtime_ns)
                except OSError:
                    pass
        return mtimes

    def _watch(self):
        self._mtimes = self._snapshot()
        while not self._stop.is_set():
            time.sleep(self.poll_interval)
            current = self._snapshot()
            if current != self._mtimes:
                self._reload = True
                self._mtimes = current
                break

    def start(self):
        self._thread = threading.Thread(target=self._watch, daemon=True)
        self._thread.start()

    def stop(self):
        self._stop.set()
        if self._thread:
            self._thread.join(timeout=2)

    def serve_forever(self):
        self.start()
        with socketserver.TCPServer(("", self.port), lambda *a, **k: ReloadHandler(*a, directory=str(self.directory), **k)) as httpd:
            print(f"nemotron-site dev server on http://localhost:{self.port} (serving {self.directory})")
            try:
                httpd.serve_forever()
            except KeyboardInterrupt:
                pass
            finally:
                self.stop()
                httpd.server_close()


__all__ = ["DevServer"]
