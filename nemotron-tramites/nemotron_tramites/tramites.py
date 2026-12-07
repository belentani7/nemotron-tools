"""Tramites inmigracion: requisitos, estados."""

from __future__ import annotations

import json
from pathlib import Path


class TramitesDB:
    def __init__(self, path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.items = []
        if self.path.exists():
            self.items = json.loads(self.path.read_text(encoding="utf-8"))

    def save(self):
        self.path.write_text(json.dumps(self.items, ensure_ascii=False, indent=2), encoding="utf-8")

    def add(self, nombre, requisitos, estado="pendiente"):
        self.items.append({"nombre": nombre, "requisitos": requisitos, "estado": estado})
        self.save()

    def list(self):
        return self.items

    def set_estado(self, nombre, estado):
        for it in self.items:
            if it["nombre"] == nombre:
                it["estado"] = estado
                break
        self.save()
