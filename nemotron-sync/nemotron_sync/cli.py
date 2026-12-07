"""Command-line interface for nemotron-sync."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .engine import sync
from .state import StateDB


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="nemotron-sync",
        description="Bidirectional folder synchronization with SHA-256 checksum verification.",
    )
    parser.add_argument("source", type=Path, help="Source folder")
    parser.add_argument("destination", type=Path, help="Destination folder")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show what would change without writing anything",
    )
    parser.add_argument(
        "--delete",
        action="store_true",
        help="Delete files in destination that no longer exist in source",
    )
    parser.add_argument(
        "--state-file",
        type=Path,
        default=Path.home() / ".nemotron-sync-state.sqlite",
        help="Path to the SQLite fingerprint cache",
    )
    parser.add_argument(
        "--no-state",
        action="store_true",
        help="Disable the persistent state cache (re-hash every file)",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    state: StateDB | None = None
    if not args.no_state:
        state = StateDB(args.state_file)

    try:
        counters = sync(
            args.source,
            args.destination,
            dry_run=args.dry_run,
            delete=args.delete,
            state=state,
        )
    except NotADirectoryError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    finally:
        if state is not None:
            state.close()

    mode = "[dry-run] " if args.dry_run else ""
    print(
        f"{mode}synced {args.source} -> {args.destination}: "
        f"{counters['copied']} copied, {counters['skipped']} skipped, "
        f"{counters['deleted']} deleted, {counters['errors']} errors"
    )
    return 0 if counters["errors"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
