"""CLI para nemotron-salud."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .salud import SaludLGBT


def build_parser():
    p = argparse.ArgumentParser(prog="nemotron-salud", description="Salud LGBT+: guias, historiales medicos.")
    p.add_argument("db", type=Path)
    sub = p.add_subparsers(dest="command", required=True)
    g = sub.add_parser("guia")
    g.add_argument("tema")
    sub.add_parser("guias")
    r = sub.add_parser("registro")
    r.add_argument("fecha")
    r.add_argument("tipo")
    r.add_argument("nota")
    sub.add_parser("historial")
    return p


def main(argv=None):
    p = build_parser()
    args = p.parse_args(argv)
    s = SaludLGBT(args.db)
    if args.command == "guia":
        txt = s.guia(args.tema)
        print(txt if txt else "guia no disponible")
        return 0 if txt else 1
    elif args.command == "guias":
        for k in s.GUIAS:
            print(k)
    elif args.command == "registro":
        s.add_registro(args.fecha, args.tipo, args.nota)
        print("registro agregado")
    elif args.command == "historial":
        for h in s.list():
            print(f"{h['fecha']} [{h['tipo']}]: {h['nota']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
