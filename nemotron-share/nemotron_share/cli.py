"""CLI para nemotron-share."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .share import ShareStore


def build_parser():
    p = argparse.ArgumentParser(prog="nemotron-share", description="Tokens de descarga unica con expiracion.")
    p.add_argument("db", type=Path, help="Base de datos de compartir")
    sub = p.add_subparsers(dest="command", required=True)
    c = sub.add_parser("create", help="Crear un token de compartir")
    c.add_argument("file", type=Path)
    c.add_argument("--ttl", type=int, default=3600)
    c.add_argument("--max-downloads", type=int, default=1)
    g = sub.add_parser("get", help="Resolver un token a una ruta de archivo")
    g.add_argument("token")
    return p


def main(argv=None):
    p = build_parser()
    args = p.parse_args(argv)
    store = ShareStore(args.db)
    try:
        if args.command == "create":
            token = store.create(args.file, args.ttl, args.max_downloads)
            print(token)
        elif args.command == "get":
            path = store.claim(args.token)
            if path is None:
                print("token invalido o expirado", file=sys.stderr)
                return 1
            print(path)
    finally:
        store.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
