"""Herramienta de ensenanza abierta: lecciones, cuestionarios, progreso."""

from __future__ import annotations

import json
from pathlib import Path


class Lesson:
    def __init__(self, title, content, quiz):
        self.title = title
        self.content = content
        self.quiz = quiz


class Classroom:
    def __init__(self, db):
        self.db = Path(db)
        self.db.parent.mkdir(parents=True, exist_ok=True)
        self.progress = {}
        if self.db.exists():
            self.progress = json.loads(self.db.read_text(encoding="utf-8"))

    def save(self):
        self.db.write_text(json.dumps(self.progress, ensure_ascii=False, indent=2), encoding="utf-8")

    def mark(self, lesson, score):
        self.progress[lesson] = score
        self.save()

    def score(self, lesson):
        return self.progress.get(lesson)


def run_quiz(lesson):
    score = 0
    for q in lesson.quiz:
        print(q["q"])
        for i, o in enumerate(q["options"], 1):
            print(f"  {i}. {o}")
        try:
            ans = int(input("> "))
        except ValueError:
            ans = 0
        if 1 <= ans <= len(q["options"]) and q["options"][ans - 1] == q["answer"]:
            score += 1
    return score
