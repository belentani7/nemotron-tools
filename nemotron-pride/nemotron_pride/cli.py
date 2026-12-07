"""CLI para nemotron-pride."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .pride import Orgullo


def build_parser():
    p = argparse.ArgumentParser(prog="nemotron-pride", description="Orgullo LGBT+: historia, fechas, banderas.")
    p.add_argument("db", type=Path)
    sub = p.add_subparsers(dest="command", required=True)
    b = sub.add_parser("bandera")
    b.add_argument("nombre")
    f = sub.add_parser("fecha")
    f.add_argument("dia")
    sub.add_parser("banderas")
    sub.add_parser("fechas")
    n = sub.add_parser("nota")
    n.add_argument("titulo")
    n.add_argument("texto")
    sub.add_parser("notas")
    return p


def main(argv=None):
    p = build_parser()
    args = p.parse_args(argv)
    org = Orgullo(args.db)
    if args.command == "bandera":
        cols = org.bandera(args.nombre)
        if cols is None:
            print("bandera no encontrada", file=sys.stderr)
            return 1
        print(f"{args.nombre}: {', '.join(cols)}")
    elif args.command == "fecha":
        txt = org.fecha(args.dia)
        print(txt if txt else "fecha no registrada")
    elif args.command == "banderas":
        for k in org.BANDERAS:
            print(k)
    elif args.command == "fechas":
        for k, v in org.FECHAS.items():
            print(f"{k}: {v}")
    elif args.command == "nota":
        org.add_nota(args.titulo, args.texto)
        print("nota agregada")
    elif args.command == "notas":
        for n in org.list_notas():
            print(f"- {n['titulo']}: {n['texto']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
