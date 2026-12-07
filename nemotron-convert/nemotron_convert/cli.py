"""CLI para nemotron-convert."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .convert import csv_to_json, json_to_csv, md_to_html, case_transform


def build_parser():
    p = argparse.ArgumentParser(prog="nemotron-convert", description="Convertidor CSV/JSON/MD/HTML y casos de texto.")
    sub = p.add_subparsers(dest="command", required=True)
    cj = sub.add_parser("csv2json")
    cj.add_argument("file", type=Path)
    jc = sub.add_parser("json2csv")
    jc.add_argument("file", type=Path)
    jc.add_argument("out", type=Path)
    mh = sub.add_parser("md2html")
    mh.add_argument("file", type=Path)
    cs = sub.add_parser("case")
    cs.add_argument("text")
    cs.add_argument("mode", choices=["snake", "camel", "title"])
    return p


def main(argv=None):
    p = build_parser()
    args = p.parse_args(argv)
    if args.command == "csv2json":
        print(csv_to_json(args.file))
    elif args.command == "json2csv":
        json_to_csv(args.file, args.out)
        print(f"escribi {args.out}")
    elif args.command == "md2html":
        print(md_to_html(args.file.read_text(encoding="utf-8")))
    elif args.command == "case":
        print(case_transform(args.text, args.mode))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
