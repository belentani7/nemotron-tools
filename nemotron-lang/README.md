# Nemotron Lang

Tarjetas de vocabulario con repetición espaciada y mazos JSON.

## Frontend

This repo includes a production-grade HTML/CSS/JS frontend (`index.html`, `css/`, `js/`)
following the Nemotron design system: design tokens, dark/light theme, ES/EN/PT i18n,
accessibility (skip link, focus trap, keyboard nav, ARIA), and Canvas charts.

Open `index.html` in a browser or serve it with any static file server.

## CLI

```bash
nemotron-lang ingles.json add
```

## Tests

1 test file(s). Run with:

```bash
python -m pytest tests/
```

or directly:

```bash
python tests/test_lang.py
```

## Installation

```bash
pip install -e .
nemotron-lang --help
```
