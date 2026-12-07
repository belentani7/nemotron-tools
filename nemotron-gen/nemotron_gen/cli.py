"""CLI para nemotron-gen."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .scaffolder import scaffold, render_template


def build_parser():
    p = argparse.ArgumentParser(prog="nemotron-gen", description="Andamiaje de proyectos desde plantillas con {{var}}.")
    p.add_argument("template", type=Path, help="Carpeta de plantilla")
    p.add_argument("output", type=Path, help="Carpeta de salida")
    p.add_argument("--var", action="append", default=[], help="clave=valor (repetible)")
    return p


def main(argv=None):
    p = build_parser()
    args = p.parse_args(argv)
    vars = {}
    for item in args.var:
        if "=" not in item:
            print(f"invalido --var: {item}", file=sys.stderr)
            return 2
        k, _, v = item.partition("=")
        vars[k] = v
    created = scaffold(args.template, args.output, vars)
    for c in created:
        print(f"creado {c}")
    print(f"andamiaje {len(created)} archivos -> {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
