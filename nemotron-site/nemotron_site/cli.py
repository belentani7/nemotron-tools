"""Command-line interface for nemotron-site."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .builder import build
from .server import DevServer


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="nemotron-site",
        description="Static site generator: Markdown to HTML with sitemap and RSS.",
    )
    parser.add_argument("source", type=Path, help="Source folder with Markdown pages")
    parser.add_argument("destination", type=Path, help="Output folder for HTML")
    parser.add_argument("--base-url", default="", help="Base URL for sitemap and feed links")
    parser.add_argument("--serve", action="store_true", help="Start a live-reload dev server after building")
    parser.add_argument("--port", type=int, default=8000, help="Dev server port (default: 8000)")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if not args.source.is_dir():
        print(f"error: source is not a directory: {args.source}", file=sys.stderr)
        return 2

    counters = build(args.source, args.destination, base_url=args.base_url)
    print(
        f"built {counters['pages']} pages -> {args.destination} "
        f"({counters['assets']} assets, {counters['errors']} errors)"
    )

    if args.serve:
        DevServer(args.destination, args.port).serve_forever()

    return 0 if counters["errors"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
