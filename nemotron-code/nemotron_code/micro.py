"""Micro-lecciones interactivas para aprender Python."""

from __future__ import annotations

import sys
from io import StringIO


class MicroLesson:
    def __init__(self, title, code, check_src):
        self.title = title
        self.code = code
        self.check_src = check_src

    def run_check(self, user_code):
        ns = {}
        buf = StringIO()
        old = sys.stdout
        sys.stdout = buf
        try:
            exec(user_code, ns)
            exec(self.check_src, ns)
        except Exception as exc:
            sys.stdout = old
            return False, f"Error: {exc}"
        finally:
            sys.stdout = old
        return True, "Correcto"


LESSONS = {
    "hola": MicroLesson(
        "Hola mundo",
        'print("Hola, mundo")',
        'assert "Hola, mundo" in __import__("sys").stdout.getvalue()',
    ),
    "suma": MicroLesson(
        "Suma",
        "resultado = 2 + 3",
        "assert resultado == 5",
    ),
}
