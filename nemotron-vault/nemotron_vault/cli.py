"""Command-line interface for nemotron-vault."""

from __future__ import annotations

import argparse
import getpass
import sys
from pathlib import Path

from .vault import Vault


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="nemotron-vault",
        description="Local encrypted secrets manager (AES-256-GCM, PBKDF2). No cloud.",
    )
    parser.add_argument("vault_file", type=Path, help="Path to the vault database file")
    sub = parser.add_subparsers(dest="command", required=True)

    set_p = sub.add_parser("set", help="Store a secret")
    set_p.add_argument("name", help="Secret name")
    set_p.add_argument("value", nargs="?", help="Secret value (prompted if omitted)")

    sub.add_parser("get", help="Retrieve a secret").add_argument("name", help="Secret name")
    sub.add_parser("list", help="List secret names")
    sub.add_parser("del", help="Delete a secret").add_argument("name", help="Secret name")

    return parser


def read_password(prompt: str = "Vault password: ") -> str:
    return getpass.getpass(prompt)


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    password = read_password()
    vault = Vault(args.vault_file, password)
    try:
        if args.command == "set":
            value = args.value
            if value is None:
                value = getpass.getpass(f"Value for {args.name}: ")
            vault.set_secret(args.name, value)
            print(f"stored {args.name}")
        elif args.command == "get":
            value = vault.get_secret(args.name)
            if value is None:
                print(f"secret not found: {args.name}", file=sys.stderr)
                return 1
            print(value)
        elif args.command == "list":
            for name in vault.list_secrets():
                print(name)
        elif args.command == "del":
            if vault.remove_secret(args.name):
                print(f"deleted {args.name}")
            else:
                print(f"secret not found: {args.name}", file=sys.stderr)
                return 1
    finally:
        vault.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
