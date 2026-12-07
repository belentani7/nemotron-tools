"""CLI for nemotron-notes."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .notes import NotesDB


def build_parser():
    p = argparse.ArgumentParser(prog="nemotron-notes", description="Notas Markdown locales con FTS5 y enlaces [[wiki]].")
    p.add_argument("db", type=Path, help="Base de datos de notas")
    sub = p.add_subparsers(dest="command", required=True)
    add = sub.add_parser("add", help="Agregar o actualizar una nota")
    add.add_argument("title")
    add.add_argument("body", nargs="?")
    sub.add_parser("list")
    search = sub.add_parser("search", help="Busqueda de texto completo")
    search.add_argument("query")
    sub.add_parser("get").add_argument("title")
    return p


def main(argv=None):
    p = build_parser()
    args = p.parse_args(argv)
    db = NotesDB(args.db)
    try:
        if args.command == "add":
            body = args.body
            if body is None:
                body = sys.stdin.read()
            db.upsert(args.title, body)
            print(f"nota '{args.title}' guardada")
        elif args.command == "list":
            for n in db.list_all():
                print(f"{n['id']:3d}  {n['title']}")
        elif args.command == "search":
            for n in db.search(args.query):
                print(f"{n['id']:3d}  {n['title']}")
                print(f"    {n['body'][:120]}")
        elif args.command == "get":
            n = db.get(args.title)
            if not n:
                print(f"nota no encontrada: {args.title}", file=sys.stderr)
                return 1
            print(f"# {n['title']}\n{n['body']}")
    finally:
        db.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
