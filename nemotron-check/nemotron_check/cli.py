"""CLI para nemotron-check."""

from __future__ import annotations

import argparse
import sys

from .checker import check_http, check_port, check_ssl


def build_parser():
    p = argparse.ArgumentParser(prog="nemotron-check", description="Comprobador de salud de endpoints, puertos, SSL.")
    p.add_argument("--http", help="URL a comprobar")
    p.add_argument("--port", nargs=2, metavar=("HOST", "PORT"), help="TCP host puerto")
    p.add_argument("--ssl", nargs=2, metavar=("HOST", "PORT"), help="SSL host puerto")
    return p


def main(argv=None):
    p = build_parser()
    args = p.parse_args(argv)
    if args.http:
        print(check_http(args.http))
    if args.port:
        print(check_port(args.port[0], int(args.port[1])))
    if args.ssl:
        print(check_ssl(args.ssl[0], int(args.ssl[1])))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
