"""CLI para nemotron-timer."""

from __future__ import annotations

import argparse
import sys

from .timer import Timer, Cronometro


def build_parser():
    p = argparse.ArgumentParser(prog="nemotron-timer", description="Temporizador y cronometro de consola.")
    p.add_argument("segundos", type=int, nargs="?", help="Segundos para cuenta regresiva")
    p.add_argument("--cron", action="store_true", help="Cronometro (Enter para parar)")
    return p


def main(argv=None):
    p = build_parser()
    args = p.parse_args(argv)
    if args.cron:
        c = Cronometro()
        c.iniciar()
        print("Cronometro iniciado. Enter para parar...")
        input()
        print(f"Tiempo: {c.detener():.2f}s")
    elif args.segundos is not None:
        Timer(args.segundos).cuenta_regresiva()
    else:
        print("Usa: nemotron-timer 60  o  nemotron-timer --cron")
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
