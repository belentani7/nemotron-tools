import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from nemotron_site.parser import parse_page, render_markdown
from nemotron_site.templating import render
from nemotron_site.builder import build


def test_parse_page_without_frontmatter():
    meta, body = parse_page("just markdown\n")
    assert meta == {}
    assert body == "just markdown\n"


def test_parse_page_with_frontmatter():
    text = "---\ntitle: Hola\ndate: 2026-12-06\n---\n\n# Cuerpo\n"
    meta, body = parse_page(text)
    assert meta["title"] == "Hola"
    assert meta["date"] == "2026-12-06"
    assert "# Cuerpo" in body


def test_render_markdown():
    html_out = render_markdown("# Título\n\nLista:\n- a\n- b\n")
    assert "<h1>Título</h1>" in html_out
    assert "<ul>" in html_out
    assert "<strong>" in render_markdown("**negrita**")


def test_render_variables_and_blocks():
    tmpl = "{% block head %}<title>{{ site.title }}</title>{% endblock %}\n<body>{{ page.title }}</body>"
    out = render(tmpl, {"site": {"title": "Mi sitio"}, "page": {"title": "Entrada"}})
    assert "<title>Mi sitio</title>" in out
    assert "<body>Entrada</body>" in out


def test_build_end_to_end(tmp_path):
    src = tmp_path / "src"
    dst = tmp_path / "out"
    (src / "posts").mkdir(parents=True)
    (src / "assets").mkdir(parents=True)
    (src / "posts" / "a.md").write_text("---\ntitle: A\ndate: 2026-01-01\n---\n\n# A\n")
    (src / "assets" / "style.css").write_text("body{color:red}")
    counters = build(src, dst, base_url="https://example.com")
    assert counters["pages"] == 1
    assert counters["assets"] == 1
    assert (dst / "posts" / "a.html").exists()
    assert (dst / "assets" / "style.css").exists()
    assert (dst / "sitemap.xml").exists()
    assert (dst / "feed.xml").exists()
    assert (dst / "index.html").exists()


if __name__ == "__main__":
    import tempfile

    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        test_parse_page_without_frontmatter()
        test_parse_page_with_frontmatter()
        test_render_markdown()
        test_render_variables_and_blocks()
        test_build_end_to_end(td)
    print("SITE TESTS PASSED")
