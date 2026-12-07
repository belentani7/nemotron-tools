"""Andamiaje de proyectos desde plantillas con sustitucion {{var}}."""

from __future__ import annotations

import re
from pathlib import Path

_VAR_RE = re.compile(r"\{\{\s*(\w+)\s*\}\}")


def render_template(text, vars):
    return _VAR_RE.sub(lambda m: str(vars.get(m.group(1), m.group(0))), text)


def scaffold(template_dir, output_dir, vars):
    template_dir = Path(template_dir)
    output_dir = Path(output_dir)
    created = []
    for src in template_dir.rglob("*"):
        rel = src.relative_to(template_dir)
        out_name = render_template(rel.as_posix(), vars)
        out_path = output_dir / out_name
        if src.is_dir():
            out_path.mkdir(parents=True, exist_ok=True)
            continue
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(render_template(src.read_text(encoding="utf-8"), vars), encoding="utf-8")
        created.append(out_path.as_posix())
    return created
