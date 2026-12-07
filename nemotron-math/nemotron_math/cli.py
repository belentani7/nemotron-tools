"""CLI para nemotron-math."""

from __future__ import annotations

import argparse
import sys

from .math import add_frac, mul_frac, convert, is_prime


def build_parser():
    p = argparse.ArgumentParser(prog="nemotron-math", description="Tutor matematico: fracciones, conversiones, primos.")
    p.add_argument("--frac-add", nargs=2, metavar=("A", "B"))
    p.add_argument("--frac-mul", nargs=2, metavar=("A", "B"))
    p.add_argument("--convert", nargs=3, metavar=("VAL", "DESDE", "A"))
    p.add_argument("--prime", type=int)
    return p


def main(argv=None):
    p = build_parser()
    args = p.parse_args(argv)
    if args.frac_add:
        print(add_frac(*args.frac_add))
    if args.frac_mul:
        print(mul_frac(*args.frac_mul))
    if args.convert:
        print(convert(float(args.convert[0]), args.convert[1], args.convert[2]))
    if args.prime is not None:
        print(is_prime(args.prime))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
