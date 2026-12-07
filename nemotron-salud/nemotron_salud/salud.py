"""Salud LGBT+: guias, historiales, recordatorios medicos."""

from __future__ import annotations

import json
from pathlib import Path


class SaludLGBT:
    GUIAS = {
        "trans": "Atencion de afirmacion de genero: hormonas, cirugias, salud mental.",
        "prep": "PrEP: profilaxis pre-exposicion al VIH.",
        "vih": "VIH: deteccion, tratamiento, carga indetectable.",
    }

    def __init__(self, path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.historial = []
        if self.path.exists():
            self.historial = json.loads(self.path.read_text(encoding="utf-8"))

    def save(self):
        self.path.write_text(json.dumps(self.historial, ensure_ascii=False, indent=2), encoding="utf-8")

    def guia(self, tema):
        return self.GUIAS.get(tema)

    def add_registro(self, fecha, tipo, nota):
        self.historial.append({"fecha": fecha, "tipo": tipo, "nota": nota})
        self.save()

    def list(self):
        return self.historial
