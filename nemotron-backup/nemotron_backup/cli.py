"""Command-line interface for nemotron-backup."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .engine import backup, restore, verify


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="nemotron-backup",
        description="Incremental deduplicated local backup with checksum verification.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    b = sub.add_parser("backup", help="Create a snapshot")
    b.add_argument("source", type=Path, help="Folder to back up")
    b.add_argument("repo", type=Path, help="Backup repository folder")
    b.add_argument("name", help="Snapshot name")

    r = sub.add_parser("restore", help="Restore a snapshot")
    r.add_argument("name", help="Snapshot name")
    r.add_argument("repo", type=Path, help="Backup repository folder")
    r.add_argument("dest", type=Path, help="Destination folder")

    sub.add_parser("verify", help="Verify repository integrity").add_argument(
        "repo", type=Path, help="Backup repository folder"
    )

    sub.add_parser("list", help="List snapshots").add_argument(
        "repo", type=Path, help="Backup repository folder"
    )

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        if args.command == "backup":
            stats = backup(args.source, args.repo, args.name)
            print(
                f"snapshot '{args.name}': {stats['files']} files, "
                f"{stats['chunks_new']} new chunks / {stats['chunks_total']} total, "
                f"{stats['bytes']} bytes"
            )
        elif args.command == "restore":
            stats = restore(args.name, args.repo, args.dest)
            print(
                f"restored '{args.name}' -> {args.dest}: "
                f"{stats['files']} files, {stats['bytes']} bytes"
            )
        elif args.command == "verify":
            stats = verify(args.repo)
            print(
                f"verify {args.repo}: {stats['ok']} ok, "
                f"{stats['bad']} bad, {stats['missing']} missing / {stats['total']} chunks"
            )
            return 0 if stats["bad"] == 0 and stats["missing"] == 0 else 1
        elif args.command == "list":
            from .store import ChunkStore

            store = ChunkStore(args.repo)
            try:
                for s in store.list_snapshots():
                    print(f"{s['id']:3d}  {s['name']}  {s['source']}  ({s['file_count']} files, {s['total_bytes']} bytes)")
            finally:
                store.close()
    except (NotADirectoryError, KeyError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
