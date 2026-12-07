"""CLI para nemotron-live."""

from __future__ import annotations

import argparse
import sys

from .watcher import LiveWatcher


def build_parser():
    p = argparse.ArgumentParser(prog="nemotron-live", description="Observador de archivos con live-reload.")
    p.add_argument("watch", help="Carpeta a vigilar")
    p.add_argument("command", help="Comando a ejecutar al cambiar")
    p.add_argument("--debounce", type=float, default=0.5)
    return p


def main(argv=None):
    p = build_parser()
    args = p.parse_args(argv)
    LiveWatcher(args.watch, args.command, args.debounce).run()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
