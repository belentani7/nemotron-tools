"""Orgullo LGBT+: historia, fechas, banderas."""

from __future__ import annotations

import json
from pathlib import Path


class Orgullo:
    BANDERAS = {
        "LGBT": ["rojo", "naranja", "amarillo", "verde", "azul", "violeta"],
        "Trans": ["azul claro", "rosa", "blanco", "rosa", "azul claro"],
        "Bi": ["rosa", "purpura", "azul"],
        "No binario": ["amarillo", "blanco", "purpura", "negro"],
    }
    FECHAS = {
        "28 de junio": "Dia del Orgullo LGBT (Stonewall, 1969)",
        "1 de diciembre": "Dia Mundial de la Lucha contra el SIDA",
        "31 de marzo": "Dia de la Visibilidad Trans",
    }

    def __init__(self, path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.notas = []
        if self.path.exists():
            self.notas = json.loads(self.path.read_text(encoding="utf-8"))

    def save(self):
        self.path.write_text(json.dumps(self.notas, ensure_ascii=False, indent=2), encoding="utf-8")

    def bandera(self, nombre):
        return self.BANDERAS.get(nombre)

    def fecha(self, dia):
        return self.FECHAS.get(dia)

    def add_nota(self, titulo, texto):
        self.notas.append({"titulo": titulo, "texto": texto})
        self.save()

    def list_notas(self):
        return self.notas
