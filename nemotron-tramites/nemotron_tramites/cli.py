"""CLI para nemotron-tramites."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .tramites import TramitesDB


def build_parser():
    p = argparse.ArgumentParser(prog="nemotron-tramites", description="Tramites para inmigrantes.")
    p.add_argument("db", type=Path)
    sub = p.add_subparsers(dest="command", required=True)
    a = sub.add_parser("add", help="Agregar tramite")
    a.add_argument("nombre")
    a.add_argument("req", nargs="+")
    sub.add_parser("list")
    s = sub.add_parser("estado")
    s.add_argument("nombre")
    s.add_argument("estado")
    return p


def main(argv=None):
    p = build_parser()
    args = p.parse_args(argv)
    db = TramitesDB(args.db)
    if args.command == "add":
        db.add(args.nombre, args.req)
        print(f"tramite '{args.nombre}' agregado")
    elif args.command == "list":
        for it in db.list():
            print(f"[{it['estado']}] {it['nombre']}: {', '.join(it['requisitos'])}")
    elif args.command == "estado":
        db.set_estado(args.nombre, args.estado)
        print(f"{args.nombre} -> {args.estado}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
