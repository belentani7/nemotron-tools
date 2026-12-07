"""Panel de terminal TUI solo con stdlib."""

from __future__ import annotations

import os
import shutil
import time
from datetime import datetime


class Dashboard:
    def __init__(self, refresh=1.0):
        self.refresh = refresh
        self.tasks = []

    def _clear(self):
        os.system("cls" if os.name == "nt" else "clear")

    def _frame(self, title, lines):
        width = shutil.get_terminal_size((80, 24)).columns
        inner = width - 4
        top = "+" + "-" * (width - 2) + "+"
        head = "| " + title.ljust(inner - 1) + " |"
        body = "\n".join("| " + (l[: inner - 2]).ljust(inner - 1) + " |" for l in lines)
        return f"{top}\n{head}\n{body}\n{top}"

    def render(self):
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        lines = [f"Fecha/Hora: {now}", "", "Tareas pendientes:"]
        if self.tasks:
            for i, t in enumerate(self.tasks, 1):
                lines.append(f"  {i}. {t}")
        else:
            lines.append("  (ninguna)")
        lines += ["", "Comandos: add <tarea> | done <n> | quit"]
        return self._frame("nemotron-tui dashboard", lines)

    def run(self):
        while True:
            self._clear()
            print(self.render())
            try:
                cmd = input("> ").strip()
            except (EOFError, KeyboardInterrupt):
                print()
                break
            if not cmd:
                continue
            if cmd == "quit":
                break
            elif cmd.startswith("add "):
                self.tasks.append(cmd[4:].strip())
            elif cmd.startswith("done "):
                try:
                    self.tasks.pop(int(cmd[5:].strip()) - 1)
                except (ValueError, IndexError):
                    pass
            time.sleep(0.1)
