"""CLI para nemotron-code."""

from __future__ import annotations

import argparse
import sys

from .micro import LESSONS


def build_parser():
    p = argparse.ArgumentParser(prog="nemotron-code", description="Aprender Python con micro-lecciones.")
    p.add_argument("lesson", nargs="?", help="Clave de la leccion")
    p.add_argument("--list", action="store_true")
    p.add_argument("--code", help="Codigo de usuario para comprobar")
    return p


def main(argv=None):
    p = build_parser()
    args = p.parse_args(argv)
    if args.list:
        for k, v in LESSONS.items():
            print(f"{k}: {v.title}")
        return 0
    if not args.lesson:
        print("Especifica una leccion o --list")
        return 2
    les = LESSONS.get(args.lesson)
    if not les:
        print(f"Leccion no encontrada: {args.lesson}")
        return 2
    print(f"# {les.title}")
    print("Escribe tu codigo y usa --code para verificar.")
    if args.code:
        ok, msg = les.run_check(args.code)
        print(msg)
        return 0 if ok else 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
