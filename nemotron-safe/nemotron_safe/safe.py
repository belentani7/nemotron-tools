"""Red segura LGBT+: lugares seguros, contactos de emergencia."""

from __future__ import annotations

import json
from pathlib import Path


class RedSegura:
    def __init__(self, path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.lugares = []
        self.contactos = []
        if self.path.exists():
            data = json.loads(self.path.read_text(encoding="utf-8"))
            self.lugares = data.get("lugares", [])
            self.contactos = data.get("contactos", [])

    def save(self):
        self.path.write_text(json.dumps({"lugares": self.lugares, "contactos": self.contactos}, ensure_ascii=False, indent=2), encoding="utf-8")

    def add_lugar(self, nombre, tipo, direccion, seguro=True):
        self.lugares.append({"nombre": nombre, "tipo": tipo, "direccion": direccion, "seguro": seguro})
        self.save()

    def add_contacto(self, nombre, telefono, rol):
        self.contactos.append({"nombre": nombre, "telefono": telefono, "rol": rol})
        self.save()

    def list_lugares(self):
        return self.lugares

    def list_contactos(self):
        return self.contactos
