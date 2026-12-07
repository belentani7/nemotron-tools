"""CLI para nemotron-derechos."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .derechos import DerechosLGBT


def build_parser():
    p = argparse.ArgumentParser(prog="nemotron-derechos", description="Derechos LGBT+: leyes, protecciones, denuncias.")
    p.add_argument("db", type=Path)
    sub = p.add_subparsers(dest="command", required=True)
    l = sub.add_parser("ley")
    l.add_argument("pais")
    sub.add_parser("paises")
    d = sub.add_parser("denuncia")
    d.add_argument("fecha")
    d.add_argument("lugar")
    d.add_argument("descripcion")
    sub.add_parser("denuncias")
    return p


def main(argv=None):
    p = build_parser()
    args = p.parse_args(argv)
    der = DerechosLGBT(args.db)
    if args.command == "ley":
        txt = der.ley(args.pais)
        print(txt if txt else "pais no registrado")
        return 0 if txt else 1
    elif args.command == "paises":
        for k in der.paises():
            print(k)
    elif args.command == "denuncia":
        der.add_denuncia(args.fecha, args.lugar, args.descripcion)
        print("denuncia registrada")
    elif args.command == "denuncias":
        for d in der.list():
            print(f"{d['fecha']} {d['lugar']}: {d['descripcion']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
