"""Template engine: placeholder substitution and {% block %} inheritance."""

from __future__ import annotations

import re
from pathlib import Path

_BLOCK_RE = re.compile(r"{% block (\w+) %}(.*?){% endblock %}", re.DOTALL)
_VAR_RE = re.compile(r"\{\{\s*([\w.]+)\s*\}\}")


def _resolve(context: dict, dotted: str):
    cur: object = context
    for part in dotted.split("."):
        if isinstance(cur, dict) and part in cur:
            cur = cur[part]
        else:
            return ""
    return cur


def render(template: str, context: dict) -> str:
    """Render *template* with *context*. Supports {{ var }} and {% block %}."""
    blocks: dict[str, str] = {}
    for name, body in _BLOCK_RE.findall(template):
        blocks[name] = body

    def fill(match: re.Match) -> str:
        value = _resolve(context, match.group(1))
        return "" if value is None else str(value)

    result = _VAR_RE.sub(fill, template)
    for name, body in blocks.items():
        result = result.replace(f"{{% block {name} %}}{body}{{% endblock %}}", body)
    result = re.sub(r"{% (?:block|endblock) \w+ %}", "", result)
    return result


def load_template(name: str, templates_dir: Path) -> str:
    return (templates_dir / name).read_text(encoding="utf-8")


__all__ = ["render", "load_template"]
