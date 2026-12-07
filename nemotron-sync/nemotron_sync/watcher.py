"""Real-time file watcher that triggers sync on changes."""

from __future__ import annotations

import os
import time
from pathlib import Path
from typing import Optional

from .engine import sync


class Watcher:
    """Polls a directory tree and runs sync when mtimes change."""

    def __init__(
        self,
        watch_dir: Path | str,
        sync_dest: Path | str,
        *,
        poll_interval: float = 2.0,
        dry_run: bool = False,
        delete: bool = False,
        state=None,
    ) -> None:
        self.watch_dir = Path(watch_dir)
        self.sync_dest = Path(sync_dest)
        self.poll_interval = poll_interval
        self.dry_run = dry_run
        self.delete = delete
        self.state = state
        self._mtimes: dict[str, int] = {}
        self._running = False

    def _snapshot(self) -> dict[str, int]:
        mtimes: dict[str, int] = {}
        for dirpath, _dirs, files in os.walk(self.watch_dir):
            for name in files:
                p = Path(dirpath) / name
                if p.is_file() and not p.is_symlink():
                    try:
                        mtimes[str(p.relative_to(self.watch_dir))] = int(
                            p.stat().st_mtime_ns
                        )
                    except OSError:
                        pass
        return mtimes

    def _changed(self) -> bool:
        current = self._snapshot()
        if current != self._mtimes:
            self._mtimes = current
            return True
        return False

    def start(self) -> None:
        self._running = True
        self._mtimes = self._snapshot()
        try:
            while self._running:
                time.sleep(self.poll_interval)
                if self._changed():
                    sync(
                        self.watch_dir,
                        self.sync_dest,
                        dry_run=self.dry_run,
                        delete=self.delete,
                        state=self.state,
                    )
        except KeyboardInterrupt:
            self.stop()

    def stop(self) -> None:
        self._running = False


__all__ = ["Watcher"]
