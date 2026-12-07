"""Generador de Markdown desde docstrings."""

from __future__ import annotations

import ast
import inspect
from pathlib import Path


def _args(node):
    args = [a.arg for a in node.args.args]
    if node.args.vararg:
        args.append("*" + node.args.vararg.arg)
    args += [a.arg for a in node.args.kwonlyargs]
    if node.args.kwarg:
        args.append("**" + node.args.kwarg.arg)
    return ", ".join(args)


def generate_module(path):
    path = Path(path)
    tree = ast.parse(path.read_text(encoding="utf-8"))
    lines = [f"# {path.stem}", ""]
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            lines.append(f"## `def {node.name}({_args(node)})`")
            doc = ast.get_docstring(node)
            if doc:
                lines.append("")
                lines.append(inspect.cleandoc(doc))
            lines.append("")
        elif isinstance(node, ast.ClassDef):
            lines.append(f"## class {node.name}")
            doc = ast.get_docstring(node)
            if doc:
                lines.append("")
                lines.append(inspect.cleandoc(doc))
            lines.append("")
            for item in node.body:
                if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    lines.append(f"### `def {item.name}({_args(item)})`")
                    d = ast.get_docstring(item)
                    if d:
                        lines.append("")
                        lines.append(inspect.cleandoc(d))
                    lines.append("")
    return "\n".join(lines)


def generate_dir(src, out):
    src = Path(src)
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    created = []
    for py in src.rglob("*.py"):
        md = generate_module(py)
        rel = py.relative_to(src).with_suffix(".md")
        target = out / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(md, encoding="utf-8")
        created.append(target.as_posix())
    return created
