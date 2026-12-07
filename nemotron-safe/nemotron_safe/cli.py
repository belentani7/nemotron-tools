"""CLI para nemotron-safe."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .safe import RedSegura


def build_parser():
    p = argparse.ArgumentParser(prog="nemotron-safe", description="Red segura LGBT+.")
    p.add_argument("db", type=Path)
    sub = p.add_subparsers(dest="command", required=True)
    lg = sub.add_parser("lugar")
    lg.add_argument("nombre")
    lg.add_argument("tipo")
    lg.add_argument("direccion")
    lc = sub.add_parser("contacto")
    lc.add_argument("nombre")
    lc.add_argument("telefono")
    lc.add_argument("rol")
    sub.add_parser("lugares")
    sub.add_parser("contactos")
    return p


def main(argv=None):
    p = build_parser()
    args = p.parse_args(argv)
    red = RedSegura(args.db)
    if args.command == "lugar":
        red.add_lugar(args.nombre, args.tipo, args.direccion)
        print(f"lugar seguro '{args.nombre}' agregado")
    elif args.command == "contacto":
        red.add_contacto(args.nombre, args.telefono, args.rol)
        print(f"contacto '{args.nombre}' agregado")
    elif args.command == "lugares":
        for l in red.list_lugares():
            print(f"[{'seguro' if l['seguro'] else 'cuidado'}] {l['nombre']} ({l['tipo']}) - {l['direccion']}")
    elif args.command == "contactos":
        for c in red.list_contactos():
            print(f"{c['nombre']} ({c['rol']}): {c['telefono']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
