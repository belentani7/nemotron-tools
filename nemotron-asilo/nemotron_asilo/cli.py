"""CLI para nemotron-asilo."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .asilo import AsiloProceso


def build_parser():
    p = argparse.ArgumentParser(prog="nemotron-asilo", description="Proceso de asilo: pasos y plazos.")
    p.add_argument("db", type=Path)
    sub = p.add_subparsers(dest="command", required=True)
    a = sub.add_parser("add")
    a.add_argument("numero", type=int)
    a.add_argument("nombre")
    a.add_argument("descripcion")
    a.add_argument("--plazo", default="")
    sub.add_parser("list")
    h = sub.add_parser("hecho")
    h.add_argument("numero", type=int)
    return p


def main(argv=None):
    p = build_parser()
    args = p.parse_args(argv)
    proc = AsiloProceso(args.db)
    if args.command == "add":
        proc.add_paso(args.numero, args.nombre, args.descripcion, args.plazo)
        print(f"paso {args.numero} agregado")
    elif args.command == "list":
        for p in proc.list():
            mark = "[x]" if p["hecho"] else "[ ]"
            print(f"{mark} {p['numero']}. {p['nombre']} ({p['plazo']})")
    elif args.command == "hecho":
        proc.marcar_hecho(args.numero)
        print(f"paso {args.numero} marcado como hecho")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
