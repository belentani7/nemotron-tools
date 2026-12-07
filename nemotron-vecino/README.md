# Nemotron Vecino

Red de vecinos inmigrantes: avisos, intercambios y ayuda mutua.

## Frontend

This repo includes a production-grade HTML/CSS/JS frontend (`index.html`, `css/`, `js/`)
following the Nemotron design system: design tokens, dark/light theme, ES/EN/PT i18n,
accessibility (skip link, focus trap, keyboard nav, ARIA), and Canvas charts.

Open `index.html` in a browser or serve it with any static file server.

## CLI

```bash
nemotron-vecino vecino.json publicar
```

## Tests

1 test file(s). Run with:

```bash
python -m pytest tests/
```

or directly:

```bash
python tests/test_vecino.py
```

## Installation

```bash
pip install -e .
nemotron-vecino --help
```
