"""Proceso de asilo: pasos, formularios, plazos."""

from __future__ import annotations

import json
from pathlib import Path


class AsiloProceso:
    def __init__(self, path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.pasos = []
        if self.path.exists():
            self.pasos = json.loads(self.path.read_text(encoding="utf-8"))

    def save(self):
        self.path.write_text(json.dumps(self.pasos, ensure_ascii=False, indent=2), encoding="utf-8")

    def add_paso(self, numero, nombre, descripcion, plazo=""):
        self.pasos.append({"numero": numero, "nombre": nombre, "descripcion": descripcion, "plazo": plazo, "hecho": False})
        self.save()

    def list(self):
        return self.pasos

    def marcar_hecho(self, numero):
        for p in self.pasos:
            if p["numero"] == numero:
                p["hecho"] = True
                break
        self.save()
