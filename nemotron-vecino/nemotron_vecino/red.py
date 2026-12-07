"""Red de vecinos inmigrantes: avisos e intercambio."""

from __future__ import annotations

import json
from pathlib import Path


class RedVecinos:
    def __init__(self, path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.avisos = []
        if self.path.exists():
            self.avisos = json.loads(self.path.read_text(encoding="utf-8"))

    def save(self):
        self.path.write_text(json.dumps(self.avisos, ensure_ascii=False, indent=2), encoding="utf-8")

    def publicar(self, autor, tipo, texto):
        self.avisos.append({"autor": autor, "tipo": tipo, "texto": texto})
        self.save()

    def list(self):
        return self.avisos
