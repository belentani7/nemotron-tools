"""CLI para nemotron-tui."""

from __future__ import annotations

import argparse
import sys

from .dashboard import Dashboard


def build_parser():
    p = argparse.ArgumentParser(prog="nemotron-tui", description="Panel de terminal con refresco en vivo.")
    p.add_argument("--refresh", type=float, default=1.0)
    return p


def main(argv=None):
    p = build_parser()
    args = p.parse_args(argv)
    dash = Dashboard(refresh=args.refresh)
    try:
        dash.run()
    except KeyboardInterrupt:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
