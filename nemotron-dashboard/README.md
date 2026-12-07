# nemotron-dashboard

Panel web de herramientas Nemotron. Frontend real con HTML semántico, design tokens en CSS, accesibilidad (WCAG), internacionalización ES/EN/PT, temas claro/oscuro, gráficos Canvas y catálogo de las 30 herramientas del ecosistema.

## Estructura

```
nemotron-dashboard/
├── index.html
├── css/
│   ├── tokens.css      # Design tokens (color, tipografía, espacio)
│   ├── layout.css      # Header, nav, hero, grid, footer, stats
│   ├── components.css  # Botones, tarjetas, detalle, estados
│   └── utilities.css   # Utilitarios de utilidad
├── js/
│   ├── i18n.js         # Internacionalización
│   ├── a11y.js         # Accesibilidad (foco, teclado, ARIA)
│   ├── storage.js      # Preferencias (tema, idioma, recientes)
│   ├── components.js   # Catálogo y detalle de herramientas
│   ├── charts.js       # Gráficos Canvas (barras, donut)
│   └── app.js          # Lógica principal e inicialización
└── tests/
    └── test_dashboard.js
```

## Modo Operate (impecable)

- Scanability: jerarquía clara, sección de herramientas con filtros y búsqueda.
- Consistencia: componentes reutilizables, tokens únicos, responsive.
- Accesibilidad: skip link, foco visible, navegación por teclado, ARIA, anuncios para lectores de pantalla.
- Tema claro/oscuro persistente en localStorage.

## Uso

Abrir `index.html` en el navegador, o servir con cualquier servidor estático:

```bash
python -m http.server 8000
# http://localhost:8000
```

## Instalación como paquete (opcional)

```bash
pip install .
nemotron-dashboard
```
