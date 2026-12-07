"""Monitor de procesos: vigila un comando y reinicia al fallar."""

from __future__ import annotations

import subprocess
import time


class Monitor:
    def __init__(self, command, restart=True, max_restarts=10):
        self.command = command
        self.restart = restart
        self.max_restarts = max_restarts
        self.restarts = 0

    def run(self):
        while self.restarts <= self.max_restarts:
            start = time.time()
            try:
                r = subprocess.run(self.command, shell=True)
            except KeyboardInterrupt:
                print("detenido por el usuario")
                break
            elapsed = time.time() - start
            print(f"salida {r.returncode} despues de {elapsed:.1f}s")
            if r.returncode == 0:
                break
            if not self.restart:
                break
            self.restarts += 1
            print(f"reiniciando ({self.restarts}/{self.max_restarts})...")
            time.sleep(1)
        print(f"monitor terminado, total reinicios: {self.restarts}")
