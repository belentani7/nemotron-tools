"""Tarjetas de vocabulario con repeticion espaciada."""

from __future__ import annotations

import json
import time
from pathlib import Path


class Deck:
    def __init__(self, path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.cards = []
        if self.path.exists():
            self.cards = json.loads(self.path.read_text(encoding="utf-8"))

    def save(self):
        self.path.write_text(json.dumps(self.cards, ensure_ascii=False, indent=2), encoding="utf-8")

    def add(self, front, back):
        self.cards.append({"front": front, "back": back, "interval": 1, "due": 0})
        self.save()

    def due(self):
        now = time.time()
        return [c for c in self.cards if c.get("due", 0) <= now]

    def review(self, front, correct):
        for c in self.cards:
            if c["front"] == front:
                c["interval"] = c["interval"] * 2 if correct else 1
                c["due"] = time.time() + c["interval"] * 60
                break
        self.save()
