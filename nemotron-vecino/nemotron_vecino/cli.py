"""CLI para nemotron-vecino."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .red import RedVecinos


def build_parser():
    p = argparse.ArgumentParser(prog="nemotron-vecino", description="Red de vecinos inmigrantes.")
    p.add_argument("db", type=Path)
    sub = p.add_subparsers(dest="command", required=True)
    pub = sub.add_parser("publicar")
    pub.add_argument("autor")
    pub.add_argument("tipo")
    pub.add_argument("texto")
    sub.add_parser("list")
    return p


def main(argv=None):
    p = build_parser()
    args = p.parse_args(argv)
    red = RedVecinos(args.db)
    if args.command == "publicar":
        red.publicar(args.autor, args.tipo, args.texto)
        print("aviso publicado")
    elif args.command == "list":
        for a in red.list():
            print(f"[{a['tipo']}] {a['autor']}: {a['texto']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
