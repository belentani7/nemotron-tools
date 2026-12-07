"""CLI para nemotron-mock."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .mock import run


def build_parser():
    p = argparse.ArgumentParser(prog="nemotron-mock", description="Servidor HTTP mock con record/replay.")
    p.add_argument("--host", default="127.0.0.1")
    p.add_argument("--port", type=int, default=8080)
    p.add_argument("--db", type=Path, default=Path.home() / ".nemotron-mock.sqlite")
    return p


def main(argv=None):
    p = build_parser()
    args = p.parse_args(argv)
    run(args.host, args.port, args.db)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
