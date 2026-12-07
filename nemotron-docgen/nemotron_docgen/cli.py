"""CLI para nemotron-docgen."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .docgen import generate_module, generate_dir


def build_parser():
    p = argparse.ArgumentParser(prog="nemotron-docgen", description="Markdown desde docstrings Python.")
    p.add_argument("source", type=Path, help="Archivo o carpeta Python")
    p.add_argument("output", nargs="?", type=Path, help="Archivo o carpeta de salida")
    return p


def main(argv=None):
    p = build_parser()
    args = p.parse_args(argv)
    if args.source.is_dir():
        out = args.output or Path("./docs")
        created = generate_dir(args.source, out)
        for c in created:
            print(f"escribi {c}")
        print(f"generados {len(created)} archivos markdown -> {out}")
    else:
        md = generate_module(args.source)
        if args.output:
            args.output.write_text(md, encoding="utf-8")
            print(f"escribi {args.output}")
        else:
            print(md)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
