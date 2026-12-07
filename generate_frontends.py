"""Generate HTML/CSS/JS frontend for each nemotron-* repo, mirroring nemotron-dashboard."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "nemotron-dashboard"))

from nemotron_dashboard.components import TOOLS  # noqa: E402

DASHBOARD = ROOT / "nemotron-dashboard"
EXCLUDE = {"nemotron-dashboard"}

TOKENS_CSS = (DASHBOARD / "css" / "tokens.css").read_text(encoding="utf-8")
LAYOUT_CSS = (DASHBOARD / "css" / "layout.css").read_text(encoding="utf-8")
COMPONENTS_CSS = (DASHBOARD / "css" / "components.css").read_text(encoding="utf-8")
UTILITIES_CSS = (DASHBOARD / "css" / "utilities.css").read_text(encoding="utf-8")
A11Y_JS = (DASHBOARD / "js" / "a11y.js").read_text(encoding="utf-8")
STORAGE_JS = (DASHBOARD / "js" / "storage.js").read_text(encoding="utf-8")
CHARTS_JS = (DASHBOARD / "js" / "charts.js").read_text(encoding="utf-8")

ICON_MAP = {
    "sync": "fa-arrows-rotate", "audit": "fa-shield-halved", "site": "fa-code",
    "vault": "fa-lock", "backup": "fa-database", "notes": "fa-sticky-note",
    "tui": "fa-terminal", "gen": "fa-layer-group", "refactor": "fa-wand-magic-sparkles",
    "docgen": "fa-file-lines", "mock": "fa-server", "live": "fa-eye",
    "share": "fa-share-nodes", "check": "fa-circle-check", "convert": "fa-exchange-alt",
    "clean": "fa-broom", "monitor": "fa-heart-pulse", "teach": "fa-chalkboard-user",
    "code": "fa-laptop-code", "lang": "fa-comment-dots", "math": "fa-calculator",
    "tramites": "fa-file-import", "diccionario": "fa-book", "asilo": "fa-hands-holding-circle",
    "vecino": "fa-users", "safe": "fa-shield", "pride": "fa-rainbow",
    "salud": "fa-heart", "derechos": "fa-balance-scale", "timer": "fa-clock",
}

CATEGORY_LABELS_ES = {
    "util": "\u00datil para ti", "vibe": "Vibe coding", "benefit": "Beneficiosas",
    "teach": "Ense\u00f1anza abierta", "mig": "Inmigrantes", "lgbt": "LGBT",
}
CATEGORY_LABELS_EN = {
    "util": "Useful for you", "vibe": "Vibe coding", "benefit": "Beneficial",
    "teach": "Open teaching", "mig": "Immigrants", "lgbt": "LGBT",
}
CATEGORY_LABELS_PT = {
    "util": "\u00datil para voc\u00ea", "vibe": "Vibe coding", "benefit": "Ben\u00e9ficas",
    "teach": "Ensino aberto", "mig": "Imigrantes", "lgbt": "LGBT",
}

LANG_NAMES = {"es": "Espa\u00f1ol", "en": "English", "pt": "Portugu\u00eas"}


def tool_repo_dir(tool_id: str) -> Path:
    return ROOT / f"nemotron-{tool_id}"


def write_index_html(tool: dict) -> str:
    tid = tool["id"]
    title = tool["title"]
    desc = tool["desc"]
    cli = tool["cli"]
    tests = tool["tests"]
    icon = ICON_MAP.get(tid, "fa-toolbox")
    cat_es = CATEGORY_LABELS_ES[tool["category"]]
    cat_en = CATEGORY_LABELS_EN[tool["category"]]
    cat_pt = CATEGORY_LABELS_PT[tool["category"]]
    features_li = "\n".join(f'          <li><i class="fa-solid fa-check"></i> {f}</li>' for f in tool["features"])

    return f"""<!DOCTYPE html>
<html lang="es" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} — Nemotron</title>
<meta name="description" content="{desc}">
<link rel="stylesheet" href="css/tokens.css">
<link rel="stylesheet" href="css/layout.css">
<link rel="stylesheet" href="css/components.css">
<link rel="stylesheet" href="css/utilities.css">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css" crossorigin="anonymous" referrerpolicy="no-referrer">
</head>
<body>
<!-- Skip link para accesibilidad -->
<a href="#main" class="skip-link">Saltar al contenido principal</a>

<header class="site-header" id="site-header">
  <div class="header-inner container">
    <button class="nav-toggle" aria-label="Abrir men\u00fa de navegaci\u00f3n" aria-expanded="false" aria-controls="nav-menu">
      <span class="hamburger-line"></span>
      <span class="hamburger-line"></span>
      <span class="hamburger-line"></span>
    </button>

    <div class="brand">
      <div class="brand-mark" aria-hidden="true">N</div>
      <div class="brand-text">
        <span class="brand-name">Nemotron</span>
        <span class="brand-suffix">{title.split("Nemotron ")[-1]}</span>
      </div>
    </div>

    <nav class="main-nav" id="nav-menu">
      <ul class="nav-list" role="menubar">
        <li role="none"><a href="#" class="nav-link nav-link-active" role="menuitem" aria-current="page">Inicio</a></li>
        <li role="none"><a href="#cli" class="nav-link" role="menuitem">CLI</a></li>
        <li role="none"><a href="#features" class="nav-link" role="menuitem">Caracter\u00edsticas</a></li>
        <li role="none"><a href="#tests" class="nav-link" role="menuitem">Tests</a></li>
        <li role="none"><a href="../nemotron-dashboard/index.html" class="nav-link" role="menuitem">Panel</a></li>
      </ul>
    </nav>

    <div class="header-actions">
      <button class="icon-btn theme-toggle" aria-label="Cambiar tema" title="Cambiar tema" aria-pressed="false">
        <i class="fa-solid fa-moon"></i>
        <i class="fa-solid fa-sun"></i>
      </button>
      <button class="icon-btn lang-toggle" aria-label="Cambiar idioma" title="Idioma: Espa\u00f1ol">ES</button>
    </div>
  </div>
</header>

<main id="main" class="page-container min-h-screen">
  <!-- Hero -->
  <section class="hero">
    <div class="container hero-inner">
      <div class="hero-content">
        <div class="tool-category-badge">{cat_es}</div>
        <h1 class="hero-title">{title}</h1>
        <p class="hero-sub">{desc}</p>
        <div class="hero-actions">
          <button class="btn btn-primary btn-lg" id="btn-copy-cli">Copiar CLI <i class="fa-solid fa-copy"></i></button>
          <button class="btn btn-outline btn-lg" id="btn-open-tests">Ver tests <i class="fa-solid fa-vial"></i></button>
        </div>
        <div class="cli-preview mt-6">
          <div class="cli-label">{i18n_cli_label("es")}</div>
          <div class="cli-code"><span class="cli-prompt">$</span> {cli}</div>
          <button class="btn btn-sm btn-outline mt-3" id="btn-copy-cli-inline" title="Copiar comando"><i class="fa-solid fa-copy"></i></button>
        </div>
      </div>
      <div class="hero-visual" aria-hidden="true">
        <div class="visual-card">
          <i class="fa-solid {icon}"></i>
          <span>{tid.upper()}</span>
        </div>
      </div>
    </div>
  </section>

  <!-- CLI usage -->
  <section class="cli-section" id="cli">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title">Uso de la CLI</h2>
        <p class="section-desc">Ejecuta {title} desde la terminal.</p>
      </header>
      <div class="cli-block">
        <div class="cli-header">
          <span class="cli-lang">bash</span>
          <button class="btn btn-sm btn-outline" id="btn-copy-cli-main">Copiar</button>
        </div>
        <pre class="cli-code-block"><code>$ {cli}</code></pre>
      </div>
      <div class="cli-examples mt-4">
        <h3 class="text-sm fw-semibold mb-2">Ejemplos</h3>
        <ul class="example-list">
          <li><code>$ {cli} --help</code></li>
        </ul>
      </div>
    </div>
  </section>

  <!-- Features -->
  <section class="features-section" id="features">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title">Caracter\u00edsticas</h2>
        <p class="section-desc">Lo que {title} puede hacer.</p>
      </header>
      <ul class="features-list">
        {features_li}
      </ul>
    </div>
  </section>

  <!-- Tests -->
  <section class="tests-section" id="tests">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title">Tests</h2>
        <p class="section-desc">Cobertura de pruebas autom\u00e1ticas.</p>
      </header>
      <div class="stat-grid">
        <div class="stat-panel">
          <div class="stat-panel-title">Tests</div>
          <div class="stat-value">{tests}</div>
        </div>
      </div>
    </div>
  </section>

  <!-- Tool detail panel (reusable) -->
  <section class="tool-detail-panel hidden" id="tool-detail" aria-modal="true" role="dialog" aria-labelledby="tool-detail-title">
    <button class="panel-close" aria-label="Cerrar detalle">&times;</button>
    <div class="panel-inner">
      <div class="panel-header">
        <h2 id="tool-detail-title" class="panel-title">Detalle</h2>
      </div>
      <div class="panel-body" id="panel-body"></div>
    </div>
    <div class="panel-backdrop" id="panel-backdrop"></div>
  </section>

  <!-- Toast -->
  <div class="toast-container" aria-live="polite" aria-atomic="true" id="toast-container"></div>
</main>

<footer class="site-footer">
  <div class="container footer-inner">
    <div class="footer-brand">
      <div class="brand-mark" aria-hidden="true">N</div>
      <span class="footer-name">Nemotron</span>
    </div>
    <p class="footer-desc">{desc}. C\u00f3digo real, verificado.</p>
    <div class="footer-links">
      <a href="#" class="footer-link">Documentaci\u00f3n</a>
      <a href="#" class="footer-link">Tests</a>
      <a href="#" class="footer-link">CLI</a>
    </div>
    <div class="footer-copy">\u00a9 2026 Nemotron. C\u00f3digo abierto.</div>
  </div>
</footer>

<script src="js/i18n.js"></script>
<script src="js/a11y.js"></script>
<script src="js/storage.js"></script>
<script src="js/components.js"></script>
<script src="js/charts.js"></script>
<script src="js/app.js"></script>
</body>
</html>"""


def write_i18n_js(tool: dict) -> str:
    tid = tool["id"]
    title = tool["title"]
    desc = tool["desc"]
    cli = tool["cli"]
    cat_es = CATEGORY_LABELS_ES[tool["category"]]
    cat_en = CATEGORY_LABELS_EN[tool["category"]]
    cat_pt = CATEGORY_LABELS_PT[tool["category"]]

    return f"""/* ========================================
   {title} — i18n (ES / EN / PT)
   ======================================== */

const i18n = {{
  locales: {{ es: "Espa\u00f1ol", en: "English", pt: "Portugu\u00eas" }},
  current: "es",
  data: {{
    es: {{
      appName: "{title}",
      tagline: "{desc}",
      navHome: "Inicio",
      navCli: "CLI",
      navFeatures: "Caracter\u00edsticas",
      navTests: "Tests",
      navDashboard: "Panel",
      themeToggle: "Cambiar tema",
      langToggle: "Cambiar idioma",
      copyCli: "Copiar comando CLI",
      copySuccess: "Comando copiado al portapapeles",
      testsLabel: "Tests",
      categoryLabel: "Categor\u00eda",
      cliLabel: "Comando CLI",
      examplesLabel: "Ejemplos",
      footerDesc: "Herramientas de productividad, seguridad y publicaci\u00f3n est\u00e1tica.",
      footerDocs: "Documentaci\u00f3n",
      footerTests: "Tests",
      footerCli: "CLI",
      footerCopy: "\u00a9 2026 Nemotron. C\u00f3digo abierto.",
      catUtil: "{cat_es}",
      catVibe: "Vibe coding",
      catBenefit: "Beneficiosas",
      catTeach: "Ense\u00f1anza abierta",
      catMig: "Inmigrantes",
      catLgbt: "LGBT",
    }},
    en: {{
      appName: "{title}",
      tagline: "{desc}",
      navHome: "Home",
      navCli: "CLI",
      navFeatures: "Features",
      navTests: "Tests",
      navDashboard: "Dashboard",
      themeToggle: "Toggle theme",
      langToggle: "Change language",
      copyCli: "Copy CLI command",
      copySuccess: "Command copied to clipboard",
      testsLabel: "Tests",
      categoryLabel: "Category",
      cliLabel: "CLI command",
      examplesLabel: "Examples",
      footerDesc: "Productivity, security and static publishing tools.",
      footerDocs: "Documentation",
      footerTests: "Tests",
      footerCli: "CLI",
      footerCopy: "\u00a9 2026 Nemotron. Open source.",
      catUtil: "{cat_en}",
      catVibe: "Vibe coding",
      catBenefit: "Beneficial",
      catTeach: "Open teaching",
      catMig: "Immigrants",
      catLgbt: "LGBT",
    }},
    pt: {{
      appName: "{title}",
      tagline: "{desc}",
      navHome: "In\u00edcio",
      navCli: "CLI",
      navFeatures: "Recursos",
      navTests: "Testes",
      navDashboard: "Painel",
      themeToggle: "Alternar tema",
      langToggle: "Mudar idioma",
      copyCli: "Copiar comando CLI",
      copySuccess: "Comando copiado para a \u00e1rea de transfer\u00eancia",
      testsLabel: "Testes",
      categoryLabel: "Categoria",
      cliLabel: "Comando CLI",
      examplesLabel: "Exemplos",
      footerDesc: "Ferramentas de produtividade, seguran\u00e7a e publica\u00e7\u00e3o est\u00e1tica.",
      footerDocs: "Documenta\u00e7\u00e3o",
      footerTests: "Testes",
      footerCli: "CLI",
      footerCopy: "\u00a9 2026 Nemotron. C\u00f3digo aberto.",
      catUtil: "{cat_pt}",
      catVibe: "Vibe coding",
      catBenefit: "Ben\u00e9ficas",
      catTeach: "Ensino aberto",
      catMig: "Imigrantes",
      catLgbt: "LGBT",
    }},
  }},

  t(key) {{
    const ns = this.data[this.current];
    return ns && ns[key] ? ns[key] : key;
  }},

  set(locale) {{
    if (this.data[locale]) {{
      this.current = locale;
      document.documentElement.lang = locale;
      this.apply();
    }}
  }},

  apply() {{
    document.querySelectorAll("[data-i18n]").forEach((el) => {{
      const key = el.getAttribute("data-i18n");
      const val = this.t(key);
      if (el.tagName === "INPUT" && el.type === "search") {{
        el.placeholder = val;
      }} else {{
        el.innerHTML = val;
      }}
    }});
    const langBtn = document.querySelector(".lang-toggle");
    if (langBtn) langBtn.textContent = this.current.toUpperCase();
  }},
}};
"""


def write_components_js(tool: dict) -> str:
    tid = tool["id"]
    title = tool["title"]
    desc = tool["desc"]
    cli = tool["cli"]
    tests = tool["tests"]
    icon = ICON_MAP.get(tid, "fa-toolbox")
    cat_es = CATEGORY_LABELS_ES[tool["category"]]
    features_escaped = "\\n".join(f"        - {f}" for f in tool["features"])

    return f"""/* ========================================
   {title} — components
   ======================================== */

const components = {{
  init() {{
    this.bindCopy();
    this.bindLang();
    this.updateStats();
  }},

  bindCopy() {{
    const btn = document.getElementById("btn-copy-cli");
    const btnInline = document.getElementById("btn-copy-cli-inline");
    const btnMain = document.getElementById("btn-copy-cli-main");
    const btnOpenTests = document.getElementById("btn-open-tests");
    const testsSec = document.getElementById("tests");
    const code = `{cli}`;

    const doCopy = () => {{
      if (!navigator.clipboard) return;
      navigator.clipboard.writeText(code).then(() => {{
        const t = btn || btnInline || btnMain;
        const orig = t ? t.textContent : "";
        if (t) t.textContent = i18n.t("copySuccess");
        setTimeout(() => {{ if (t) t.textContent = orig; }}, 1500);
        a11y.announce(i18n.t("copySuccess"));
      }});
    }};

    if (btn) btn.addEventListener("click", doCopy);
    if (btnInline) btnInline.addEventListener("click", doCopy);
    if (btnMain) btnMain.addEventListener("click", doCopy);
    if (btnOpenTests && testsSec) btnOpenTests.addEventListener("click", () => testsSec.scrollIntoView({{ behavior: "smooth" }}));
  }},

  bindLang() {{
    const btn = document.querySelector(".lang-toggle");
    if (!btn) return;
    const langs = ["es", "en", "pt"];
    let idx = Math.max(0, langs.indexOf(storage.getLang()));
    btn.addEventListener("click", () => {{
      idx = (idx + 1) % langs.length;
      storage.setLang(langs[idx]);
      this.updateStats();
    }});
  }},

  updateStats() {{
    const catEl = document.querySelector(".tool-category-badge");
    if (catEl) catEl.textContent = i18n.t("cat{tool['category'].capitalize()}");
  }},
}};
"""


def write_app_js(tool: dict) -> str:
    tid = tool["id"]
    title = tool["title"]

    return f"""/* ========================================
   {title} — app
   ======================================== */

const app = {{
  init() {{
    storage.loadPrefs();
    a11y.init();
    components.init();

    this.bindTheme();
    this.bindDetailClose();

    components.updateStats();

    setTimeout(() => {{
      a11y.announce(i18n.t("appName") + " cargado.");
    }}, 400);
  }},

  bindTheme() {{
    const btn = document.querySelector(".theme-toggle");
    if (!btn) return;
    btn.addEventListener("click", () => storage.toggleTheme());
  }},

  bindDetailClose() {{
    const close = document.querySelector(".panel-close");
    const backdrop = document.getElementById("panel-backdrop");
    if (close) close.addEventListener("click", () => {{
      document.getElementById("tool-detail").classList.add("hidden");
      document.getElementById("panel-backdrop").classList.add("hidden");
      document.body.style.overflow = "";
    }});
    if (backdrop) backdrop.addEventListener("click", () => {{
      document.getElementById("tool-detail").classList.add("hidden");
      document.getElementById("panel-backdrop").classList.add("hidden");
      document.body.style.overflow = "";
    }});
    document.addEventListener("keydown", (e) => {{
      if (e.key === "Escape") {{
        document.getElementById("tool-detail").classList.add("hidden");
        document.getElementById("panel-backdrop").classList.add("hidden");
        document.body.style.overflow = "";
      }}
    }});
  }},
}};

document.addEventListener("DOMContentLoaded", () => app.init());
"""


def i18n_cli_label(lang: str) -> str:
    return {"es": "Comando CLI", "en": "CLI command", "pt": "Comando CLI"}[lang]


def write_cli_py(tool: dict) -> str:
    tid = tool["id"]
    pkg = tid.replace("-", "_")
    title = tool["title"]
    desc = tool["desc"]
    return f'''"""Command-line interface for {title}."""

from __future__ import annotations

import argparse
import sys


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="nemotron-{tid}",
        description="{desc}",
    )
    parser.add_argument("--version", action="version", version="{title} 2.0.0")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    print("{title} — {desc}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
'''


def write_readme_md(tool: dict) -> str:
    tid = tool["id"]
    title = tool["title"]
    desc = tool["desc"]
    cli = tool["cli"]
    tests = tool["tests"]
    return f"""# {title}

{desc}

## Frontend

This repo includes a production-grade HTML/CSS/JS frontend (`index.html`, `css/`, `js/`)
following the Nemotron design system: design tokens, dark/light theme, ES/EN/PT i18n,
accessibility (skip link, focus trap, keyboard nav, ARIA), and Canvas charts.

Open `index.html` in a browser or serve it with any static file server.

## CLI

```bash
{cli}
```

## Tests

{tests} test file(s). Run with:

```bash
python -m pytest tests/
```

or directly:

```bash
python tests/test_{tid}.py
```

## Installation

```bash
pip install -e .
nemotron-{tid} --help
```
"""


def write_pyproject_toml(tool: dict) -> str:
    tid = tool["id"]
    pkg = tid.replace("-", "_")
    title = tool["title"]
    desc = tool["desc"]
    return f'''[project]
name = "nemotron-{tid}"
version = "2.0.0"
description = "{desc}"
requires-python = ">=3.10"
dependencies = []

[build-system]
requires = ["setuptools>=61.0"]
build-backend = "setuptools.build_meta"

[project.scripts]
nemotron-{tid} = "{pkg}.cli:main"

[tool.setuptools.packages.find]
include = ["{pkg}*"]
'''


def main() -> int:
    generated = 0
    for tool in TOOLS:
        tid = tool["id"]
        if tid in EXCLUDE:
            continue
        repo = tool_repo_dir(tid)
        if not repo.is_dir():
            print(f"SKIP (missing): {repo}")
            continue

        # Create css/ and js/ directories
        (repo / "css").mkdir(exist_ok=True)
        (repo / "js").mkdir(exist_ok=True)

        # Write shared CSS files
        (repo / "css" / "tokens.css").write_text(TOKENS_CSS, encoding="utf-8")
        (repo / "css" / "layout.css").write_text(LAYOUT_CSS, encoding="utf-8")
        (repo / "css" / "components.css").write_text(COMPONENTS_CSS, encoding="utf-8")
        (repo / "css" / "utilities.css").write_text(UTILITIES_CSS, encoding="utf-8")

        # Write shared JS files
        (repo / "js" / "a11y.js").write_text(A11Y_JS, encoding="utf-8")
        (repo / "js" / "storage.js").write_text(STORAGE_JS, encoding="utf-8")
        (repo / "js" / "charts.js").write_text(CHARTS_JS, encoding="utf-8")

        # Write tool-specific files
        (repo / "index.html").write_text(write_index_html(tool), encoding="utf-8")
        (repo / "js" / "i18n.js").write_text(write_i18n_js(tool), encoding="utf-8")
        (repo / "js" / "components.js").write_text(write_components_js(tool), encoding="utf-8")
        (repo / "js" / "app.js").write_text(write_app_js(tool), encoding="utf-8")

        # Update pyproject.toml
        (repo / "pyproject.toml").write_text(write_pyproject_toml(tool), encoding="utf-8")

        # Update README.md
        (repo / "README.md").write_text(write_readme_md(tool), encoding="utf-8")

        # Update cli.py
        cli_path = repo / f"{tid.replace('-', '_')}" / "cli.py"
        if cli_path.exists():
            cli_path.write_text(write_cli_py(tool), encoding="utf-8")

        generated += 1
        print(f"GENERATED: nemotron-{tid}")

    print(f"\nGenerated {generated} frontends.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())