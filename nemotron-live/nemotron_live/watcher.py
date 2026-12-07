"""Observador de archivos que ejecuta un comando al cambiar con debounce."""

from __future__ import annotations

import subprocess
import time
from pathlib import Path


class LiveWatcher:
    def __init__(self, watch, command, debounce=0.5):
        self.watch = Path(watch)
        self.command = command
        self.debounce = debounce
        self._mtimes = {}

    def _snapshot(self):
        mtimes = {}
        for p in self.watch.rglob("*"):
            if p.is_file():
                try:
                    mtimes[str(p)] = p.stat().st_mtime_ns
                except OSError:
                    pass
        return mtimes

    def run(self):
        self._mtimes = self._snapshot()
        print(f"vigilando {self.watch} -> {self.command}")
        try:
            while True:
                time.sleep(self.debounce)
                current = self._snapshot()
                if current != self._mtimes:
                    self._mtimes = current
                    print("cambio detectado, ejecutando comando...")
                    r = subprocess.run(self.command, shell=True)
                    print(f"codigo de salida {r.returncode}")
        except KeyboardInterrupt:
            print("detenido")
