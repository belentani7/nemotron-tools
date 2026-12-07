"""CLI para nemotron-monitor."""

from __future__ import annotations

import argparse
import sys

from .monitor import Monitor


def build_parser():
    p = argparse.ArgumentParser(prog="nemotron-monitor", description="Monitor de procesos con auto-reinicio.")
    p.add_argument("command")
    p.add_argument("--no-restart", action="store_true")
    p.add_argument("--max-restarts", type=int, default=10)
    return p


def main(argv=None):
    p = build_parser()
    args = p.parse_args(argv)
    m = Monitor(args.command, restart=not args.no_restart, max_restarts=args.max_restarts)
    m.run()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
