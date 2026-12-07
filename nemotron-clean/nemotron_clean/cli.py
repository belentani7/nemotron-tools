"""CLI para nemotron-clean."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .cleaner import scan_temp, find_duplicates, remove_empty_dirs, older_than


def build_parser():
    p = argparse.ArgumentParser(prog="nemotron-clean", description="Limpiador de disco: temporales, duplicados, carpetas vacias, archivos antiguos.")
    p.add_argument("root", type=Path)
    p.add_argument("--temp", action="store_true")
    p.add_argument("--dups", action="store_true")
    p.add_argument("--emptydirs", action="store_true")
    p.add_argument("--older", type=float, metavar="DIAS")
    p.add_argument("--delete", action="store_true")
    return p


def main(argv=None):
    p = build_parser()
    args = p.parse_args(argv)
    if args.temp:
        for f in scan_temp(args.root):
            print(f"TEMP {f}")
            if args.delete:
                f.unlink()
    if args.dups:
        for h, ps in find_duplicates(args.root).items():
            for f in ps[1:]:
                print(f"DUP {f}")
                if args.delete:
                    f.unlink()
    if args.emptydirs:
        print(f"carpetas vacias eliminadas: {remove_empty_dirs(args.root)}")
    if args.older is not None:
        for f in older_than(args.root, args.older):
            print(f"OLD {f}")
            if args.delete:
                f.unlink()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
