# Nemotron Audit

Escáner de secretos y credenciales expuestas (AWS, GitHub, claves privadas, contraseñas).

## Frontend

This repo includes a production-grade HTML/CSS/JS frontend (`index.html`, `css/`, `js/`)
following the Nemotron design system: design tokens, dark/light theme, ES/EN/PT i18n,
accessibility (skip link, focus trap, keyboard nav, ARIA), and Canvas charts.

Open `index.html` in a browser or serve it with any static file server.

## CLI

```bash
nemotron-audit ./repo
```

## Tests

7 test file(s). Run with:

```bash
python -m pytest tests/
```

or directly:

```bash
python tests/test_audit.py
```

## Installation

```bash
pip install -e .
nemotron-audit --help
```
