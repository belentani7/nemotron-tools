"""Derechos LGBT+: leyes, protecciones, denuncias."""

from __future__ import annotations

import json
from pathlib import Path


class DerechosLGBT:
    LEYES = {
        "MX": "Matrimonio igualitario (2010 CDMX, 2022 nacional). Identidad de genero en documentos.",
        "ES": "Ley Trans (2023): autodeterminacion de genero. Matrimonio igualitario (2005).",
        "BR": "Uniao homoafetiva (STF 2011). Nombre social en documentos.",
    }

    def __init__(self, path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.denuncias = []
        if self.path.exists():
            self.denuncias = json.loads(self.path.read_text(encoding="utf-8"))

    def save(self):
        self.path.write_text(json.dumps(self.denuncias, ensure_ascii=False, indent=2), encoding="utf-8")

    def ley(self, pais):
        return self.LEYES.get(pais.upper())

    def add_denuncia(self, fecha, lugar, descripcion):
        self.denuncias.append({"fecha": fecha, "lugar": lugar, "descripcion": descripcion})
        self.save()

    def list(self):
        return self.denuncias

    def paises(self):
        return list(self.LEYES.keys())
