"""Diccionario multilingue."""

from __future__ import annotations

import json
from pathlib import Path


class Diccionario:
    def __init__(self, path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.entries = []
        if self.path.exists():
            self.entries = json.loads(self.path.read_text(encoding="utf-8"))

    def save(self):
        self.path.write_text(json.dumps(self.entries, ensure_ascii=False, indent=2), encoding="utf-8")

    def add(self, palabra, traduccion, ejemplo=""):
        self.entries.append({"palabra": palabra, "traduccion": traduccion, "ejemplo": ejemplo})
        self.save()

    def buscar(self, palabra):
        for e in self.entries:
            if e["palabra"].lower() == palabra.lower():
                return e
        return None

    def list(self):
        return self.entries
