"""CLI para nemotron-diccionario."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .diccionario import Diccionario


def build_parser():
    p = argparse.ArgumentParser(prog="nemotron-diccionario", description="Diccionario multilingue.")
    p.add_argument("db", type=Path)
    sub = p.add_subparsers(dest="command", required=True)
    a = sub.add_parser("add")
    a.add_argument("palabra")
    a.add_argument("traduccion")
    a.add_argument("--ejemplo", default="")
    b = sub.add_parser("buscar")
    b.add_argument("palabra")
    sub.add_parser("list")
    return p


def main(argv=None):
    p = build_parser()
    args = p.parse_args(argv)
    d = Diccionario(args.db)
    if args.command == "add":
        d.add(args.palabra, args.traduccion, args.ejemplo)
        print(f"agregado {args.palabra}")
    elif args.command == "buscar":
        e = d.buscar(args.palabra)
        if not e:
            print("no encontrado", file=sys.stderr)
            return 1
        print(f"{e['palabra']} -> {e['traduccion']}")
        if e["ejemplo"]:
            print(f"  ej: {e['ejemplo']}")
    elif args.command == "list":
        for e in d.list():
            print(f"{e['palabra']} -> {e['traduccion']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
