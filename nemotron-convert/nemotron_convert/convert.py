"""Convertidores de formatos de archivo."""

from __future__ import annotations

import csv
import html
import json
import re
from pathlib import Path


def csv_to_json(path):
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            rows.append(row)
    return json.dumps(rows, ensure_ascii=False, indent=2)


def json_to_csv(path, out):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if not data:
        Path(out).write_text("", encoding="utf-8")
        return
    keys = list(data[0].keys())
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=keys)
        w.writeheader()
        w.writerows(data)


def md_to_html(text):
    out = []
    for line in text.splitlines():
        if line.startswith("# "):
            out.append(f"<h1>{html.escape(line[2:])}</h1>")
        elif line.startswith("## "):
            out.append(f"<h2>{html.escape(line[3:])}</h2>")
        elif line.startswith("- "):
            out.append(f"<li>{html.escape(line[2:])}</li>")
        else:
            out.append(f"<p>{html.escape(line)}</p>" if line.strip() else "")
    return "\n".join(out)


def case_transform(text, mode):
    if mode == "snake":
        s = re.sub(r"[\s-]+", "_", text).strip("_")
        return s.lower()
    if mode == "camel":
        parts = re.split(r"[\s_-]+", text)
        return parts[0].lower() + "".join(p.capitalize() for p in parts[1:])
    if mode == "title":
        return text.title()
    return text
