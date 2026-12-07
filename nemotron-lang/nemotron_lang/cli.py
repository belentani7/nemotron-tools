"""CLI para nemotron-lang."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .flashcards import Deck


def build_parser():
    p = argparse.ArgumentParser(prog="nemotron-lang", description="Entrenador de vocabulario con repeticion espaciada.")
    p.add_argument("deck", type=Path, help="Archivo de mazo JSON")
    sub = p.add_subparsers(dest="command", required=True)
    a = sub.add_parser("add", help="Agregar una tarjeta")
    a.add_argument("front")
    a.add_argument("back")
    sub.add_parser("due", help="Listar tarjetas pendientes")
    return p


def main(argv=None):
    p = build_parser()
    args = p.parse_args(argv)
    deck = Deck(args.deck)
    if args.command == "add":
        deck.add(args.front, args.back)
        print(f"agregado {args.front} -> {args.back}")
    elif args.command == "due":
        for c in deck.due():
            print(f"{c['front']} -> {c['back']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
