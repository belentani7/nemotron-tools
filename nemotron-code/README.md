# Nemotron Code

Aprender Python: micro-lecciones interactivas con ejecutor y comprobaciones.

## Frontend

This repo includes a production-grade HTML/CSS/JS frontend (`index.html`, `css/`, `js/`)
following the Nemotron design system: design tokens, dark/light theme, ES/EN/PT i18n,
accessibility (skip link, focus trap, keyboard nav, ARIA), and Canvas charts.

Open `index.html` in a browser or serve it with any static file server.

## CLI

```bash
nemotron-code hola --code
```

## Tests

2 test file(s). Run with:

```bash
python -m pytest tests/
```

or directly:

```bash
python tests/test_code.py
```

## Installation

```bash
pip install -e .
nemotron-code --help
```
