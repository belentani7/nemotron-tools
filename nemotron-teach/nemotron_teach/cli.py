"""CLI para nemotron-teach."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .teach import Lesson, Classroom, run_quiz


def build_parser():
    p = argparse.ArgumentParser(prog="nemotron-teach", description="Ensenanza abierta: lecciones, cuestionarios, progreso.")
    p.add_argument("db", type=Path, help="Base de progreso JSON")
    p.add_argument("lesson", help="Titulo de la leccion")
    p.add_argument("content", help="Contenido de la leccion")
    p.add_argument("--quiz", action="append", default=[], help="pregunta|respuesta|op1|op2|op3")
    return p


def main(argv=None):
    p = build_parser()
    args = p.parse_args(argv)
    quiz = []
    for item in args.quiz:
        parts = item.split("|")
        if len(parts) < 4:
            continue
        quiz.append({"q": parts[0], "answer": parts[1], "options": parts[2:]})
    lesson = Lesson(args.lesson, args.content, quiz)
    classroom = Classroom(args.db)
    print(f"# {lesson.title}")
    print(lesson.content)
    score = run_quiz(lesson)
    classroom.mark(args.lesson, score)
    print(f"Puntuacion: {score}/{len(quiz)}. Guardado en {args.db}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
