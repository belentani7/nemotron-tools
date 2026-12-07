"""Temporizador y cronometro de consola."""

from __future__ import annotations

import time


class Timer:
    def __init__(self, segundos):
        self.segundos = segundos

    def cuenta_regresiva(self):
        for s in range(self.segundos, 0, -1):
            mins, secs = divmod(s, 60)
            print(f"{mins:02d}:{secs:02d}", end="\r", flush=True)
            time.sleep(1)
        print("00:00  ¡Tiempo!")


class Cronometro:
    def __init__(self):
        self.inicio = None
        self.transcurrido = 0.0

    def iniciar(self):
        self.inicio = time.time()

    def detener(self):
        if self.inicio:
            self.transcurrido += time.time() - self.inicio
            self.inicio = None
        return self.transcurrido
