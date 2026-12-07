"""Site builder: Markdown source -> HTML output + sitemap + RSS feed."""

from __future__ import annotations

import html
import shutil
from datetime import datetime, timezone
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

from .parser import parse_page, render_markdown
from .templating import load_template, render


def _now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _default_base() -> str:
    return "<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><title>{{ title }}</title></head><body>{{ body }}</body></html>"


def _default_post() -> str:
    return "<h1>{{ page.title }}</h1><time>{{ page.date }}</time><div>{{ page.content }}</div>"


def _default_index() -> str:
    return "<h1>{{ title }}</h1>{{ body }}"


def build(src: Path | str, dst: Path | str, base_url: str = "") -> dict[str, int]:
    """Build a static site from Markdown sources in *src* into *dst*."""
    src = Path(src)
    dst = Path(dst)
    templates_dir = src / "_templates"
    assets_dir = src / "assets"

    dst.mkdir(parents=True, exist_ok=True)
    (dst / "assets").mkdir(parents=True, exist_ok=True)

    # Copy assets
    asset_count = 0
    if assets_dir.is_dir():
        for item in assets_dir.rglob("*"):
            if item.is_file():
                rel = item.relative_to(assets_dir)
                out = dst / "assets" / rel
                out.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(item, out)
                asset_count += 1

    # Gather pages
    pages: list[dict] = []
    for md_file in sorted(src.rglob("*.md")):
        rel = md_file.relative_to(src)
        if rel.parts[0] in {"_templates", "assets"}:
            continue
        text = md_file.read_text(encoding="utf-8")
        meta, body = parse_page(text)
        content_html = render_markdown(body)
        page = {
            "title": meta.get("title", md_file.stem),
            "date": meta.get("date", _now_iso()[:10]),
            "description": meta.get("description", ""),
            "content": content_html,
            "url": f"{base_url}/{rel.with_suffix('.html').as_posix()}",
            "path": rel.with_suffix(".html").as_posix(),
        }
        pages.append(page)

    base_template = load_template("base.html", templates_dir) if templates_dir.is_dir() else _default_base()
    post_template = load_template("post.html", templates_dir) if templates_dir.is_dir() else _default_post()
    index_template = load_template("index.html", templates_dir) if templates_dir.is_dir() else _default_index()

    counters = {"pages": 0, "assets": asset_count, "errors": 0}

    for page in pages:
        try:
            ctx = {"page": page, "pages": pages, "base_url": base_url, "now": _now_iso()}
            html_out = render(base_template, {"title": page["title"], "body": render(post_template, ctx), **ctx})
            out_path = dst / page["path"]
            out_path.parent.mkdir(parents=True, exist_ok=True)
            out_path.write_text(html_out, encoding="utf-8")
            counters["pages"] += 1
        except OSError:
            counters["errors"] += 1

    # Index
    try:
        posts_sorted = sorted(pages, key=lambda p: p["date"], reverse=True)
        posts_html = ""
        for p in posts_sorted:
            posts_html += (
                f"<article><h2><a href='{html.escape(p['url'])}'>{html.escape(p['title'])}</a></h2>"
                f"<time>{html.escape(p['date'])}</time>"
                f"<p>{html.escape(p['description'])}</p></article>"
            )
        index_ctx = {"title": "Home", "body": posts_html, "pages": pages, "base_url": base_url, "now": _now_iso()}
        (dst / "index.html").write_text(render(base_template, index_ctx), encoding="utf-8")
    except OSError:
        counters["errors"] += 1

    # Sitemap
    try:
        urls = "\n".join(
            f"  <url><loc>{xml_escape(p['url'])}</loc><lastmod>{xml_escape(p['date'])}</lastmod></url>"
            for p in pages
        )
        (dst / "sitemap.xml").write_text(
            f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n',
            encoding="utf-8",
        )
    except OSError:
        counters["errors"] += 1

    # RSS feed
    try:
        items = ""
        for p in posts_sorted[:20]:
            items += (
                f"<item><title>{xml_escape(p['title'])}</title>"
                f"<link>{xml_escape(p['url'])}</link>"
                f"<pubDate>{xml_escape(p['date'])}</pubDate>"
                f"<description>{xml_escape(p['description'])}</description></item>"
            )
        (dst / "feed.xml").write_text(
            f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0">\n<channel>\n'
            f"<title>{xml_escape(pages[0]['title'] if pages else 'Site')}</title>"
            f"<link>{xml_escape(base_url)}</link>"
            f"<lastBuildDate>{xml_escape(_now_iso())}</lastBuildDate>\n{items}\n</channel>\n</rss>\n",
            encoding="utf-8",
        )
    except OSError:
        counters["errors"] += 1

    return counters


__all__ = ["build"]
