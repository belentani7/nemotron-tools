"""CLI para nemotron-refactor."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .refactor import Refactor


def build_parser():
    p = argparse.ArgumentParser(prog="nemotron-refactor", description="Refactorizacion Python basada en AST.")
    p.add_argument("file", type=Path, help="Archivo Python a refactorizar")
    sub = p.add_subparsers(dest="command", required=True)
    f = sub.add_parser("find", help="Buscar usos de un nombre")
    f.add_argument("name")
    e = sub.add_parser("extract", help="Extraer variable en una linea")
    e.add_argument("expr")
    e.add_argument("var")
    e.add_argument("line", type=int)
    r = sub.add_parser("rename", help="Renombrar identificador")
    r.add_argument("old")
    r.add_argument("new")
    return p


def main(argv=None):
    p = build_parser()
    args = p.parse_args(argv)
    src = args.file.read_text(encoding="utf-8")
    rf = Refactor(src)
    if args.command == "find":
        for ln, col in rf.find_usages(args.name):
            print(f"{args.file}:{ln}:{col}")
    elif args.command == "extract":
        print(rf.extract_variable(args.expr, args.var, args.line))
    elif args.command == "rename":
        print(rf.rename(args.old, args.new))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
