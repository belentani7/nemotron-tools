"""CLI placeholder para nemotron-dashboard (sirve el frontend estático)."""

from __future__ import annotations

import http.server
import socketserver
import sys
from pathlib import Path


def main(argv: list[str] | None = None) -> int:
    import argparse

    parser = argparse.ArgumentParser(prog="nemotron-dashboard", description="Sirve el panel web Nemotron.")
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--dir", type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args(argv)

    handler = http.server.SimpleHTTPRequestHandler
    with socketserver.TCPServer(("", args.port), lambda *a, **k: handler(*a, directory=str(args.dir), **k)) as httpd:
        print(f"nemotron-dashboard en http://localhost:{args.port} (sirviendo {args.dir})")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
