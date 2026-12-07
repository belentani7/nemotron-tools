"""Markdown + frontmatter parser with built-in dependency-free Markdown renderer."""

from __future__ import annotations

import re
from pathlib import Path

FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.DOTALL)

_HTML_ESCAPE = {
    "&": "&amp;",
    "<": "&lt;",
    ">": "&gt;",
    '"': "&quot;",
    "'": "&#39;",
}


def escape(text: str) -> str:
    return "".join(_HTML_ESCAPE.get(ch, ch) for ch in text)


def parse_page(text: str) -> tuple[dict, str]:
    """Split *text* into (frontmatter_dict, body_markdown)."""
    match = FRONTMATTER_RE.match(text)
    if not match:
        return {}, text
    raw_meta = match.group(1)
    body = text[match.end():]
    meta: dict = {}
    for line in raw_meta.splitlines():
        if ":" not in line:
            continue
        key, _, value = line.partition(":")
        meta[key.strip()] = value.strip().strip('"').strip("'")
    return meta, body


_VAR_RE = re.compile(r"\*\*(.+?)\*\*")
_EM_RE = re.compile(r"\*(.+?)\*")
_CODE_RE = re.compile(r"`(.+?)`")
_LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
_HEAD_RE = re.compile(r"#{1,6}\s+(.+)")
_LIST_RE = re.compile(r"^[-*+]\s+(.+)")


def _inline(text: str) -> str:
    text = escape(text)
    text = _VAR_RE.sub(r"<strong>\1</strong>", text)
    text = _EM_RE.sub(r"<em>\1</em>", text)
    text = _CODE_RE.sub(r"<code>\1</code>", text)
    text = _LINK_RE.sub(r"<a href='\2'>\1</a>", text)
    return text


def render_markdown(body: str) -> str:
    """Convert Markdown *body* to HTML (dependency-free)."""
    text = body.strip()
    # fenced code blocks
    text = re.sub(
        r"```(\w+)?\n(.*?)```",
        lambda m: f"<pre><code class='{(m.group(1) or '').strip()}'>{escape(m.group(2)).rstrip()}</code></pre>",
        text,
        flags=re.DOTALL,
    )
    out: list[str] = []
    in_list = False
    for line in text.split("\n"):
        stripped = line.strip()
        if stripped.startswith("```"):
            continue
        if m := _HEAD_RE.match(stripped):
            level = len(m.group(0).split(" ")[0])
            out.append(f"<h{level}>{_inline(m.group(1))}</h{level}>")
            in_list = False
        elif _LIST_RE.match(stripped):
            if not in_list:
                out.append("<ul>")
                in_list = True
            item = _LIST_RE.sub(r"\1", stripped)
            out.append(f"<li>{_inline(item)}</li>")
        elif stripped == "":
            if in_list:
                out.append("</ul>")
                in_list = False
            out.append("")
        else:
            if in_list:
                out.append("</ul>")
                in_list = False
            out.append(f"<p>{_inline(stripped)}</p>")
    if in_list:
        out.append("</ul>")
    return "\n".join(out)


__all__ = ["parse_page", "render_markdown", "escape"]
