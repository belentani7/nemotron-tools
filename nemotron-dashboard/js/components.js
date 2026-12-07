/* ========================================
   nemotron-dashboard — components
   Renderizado del catálogo de herramientas y detalle
   ======================================== */

const TOOLS = [
  {
    id: "sync",
    title: "Nemotron Sync",
    category: "util",
    desc: "Sincronización bidireccional de carpetas con verificación SHA-256 y caché SQLite.",
    features: ["SHA-256 checksum", "Caché SQLite", "Bidireccional", "Dry-run"],
    cli: "nemotron-sync ./src ./dst",
    tests: 4,
  },
  {
    id: "audit",
    title: "Nemotron Audit",
    category: "benefit",
    desc: "Escáner de secretos y credenciales expuestas (AWS, GitHub, claves privadas, contraseñas).",
    features: ["30+ reglas", "JSON/HTML", "Lockfiles", "Fail-on severidad"],
    cli: "nemotron-audit ./repo",
    tests: 7,
  },
  {
    id: "site",
    title: "Nemotron Site",
    category: "vibe",
    desc: "Generador de sitios estáticos: Markdown + frontmatter a HTML, sitemap, RSS, live-reload.",
    features: ["Markdown", "Sitemap XML", "Feed RSS", "Servidor dev"],
    cli: "nemotron-site ./src ./out",
    tests: 5,
  },
  {
    id: "vault",
    title: "Nemotron Vault",
    category: "benefit",
    desc: "Gestor de secretos local cifrado AES-256-GCM con PBKDF2. Sin nube.",
    features: ["AES-256-GCM", "PBKDF2", "SQLite", "CLI interactiva"],
    cli: "nemotron-vault ~/.vault.db set key",
    tests: 2,
  },
  {
    id: "backup",
    title: "Nemotron Backup",
    category: "util",
    desc: "Backup incremental con deduplicación por contenido, índice SQLite y verificación de checksums.",
    features: ["Deduplicación", "zlib", "Verificación", "Snapshots"],
    cli: "nemotron-backup ./docs ./repo snap",
    tests: 2,
  },
  {
    id: "notes",
    title: "Nemotron Notes",
    category: "teach",
    desc: "Notas Markdown con búsqueda FTS5 y enlaces [[wiki]].",
    features: ["FTS5", "Enlaces wiki", "SQLite", "CLI"],
    cli: "nemotron-notes ~/.notes.db add",
    tests: 2,
  },
  {
    id: "tui",
    title: "Nemotron TUI",
    category: "vibe",
    desc: "Panel de terminal: reloj, lista de tareas y refresco en vivo. Solo stdlib.",
    features: ["Reloj", "Tareas", "Refresco", "STDlib"],
    cli: "nemotron-tui --refresh 1.0",
    tests: 1,
  },
  {
    id: "gen",
    title: "Nemotron Gen",
    category: "vibe",
    desc: "Generador de código: andamiaje de proyectos desde plantillas con {{var}}.",
    features: ["Plantillas", "{{var}}", "CLI", "Scaffolding"],
    cli: "nemotron-gen ./tpl ./out",
    tests: 2,
  },
  {
    id: "refactor",
    title: "Nemotron Refactor",
    category: "vibe",
    desc: "Refactorización Python basada en AST: buscar usos, extraer variable, renombrar.",
    features: ["AST", "Buscar usos", "Extraer var", "Renombrar"],
    cli: "nemotron-refactor modulo.py find",
    tests: 3,
  },
  {
    id: "docgen",
    title: "Nemotron Docgen",
    category: "teach",
    desc: "Documentación Markdown automática desde docstrings Python (Google/NumPy).",
    features: ["Docstrings", "Markdown", "CLI", "Dir recursivo"],
    cli: "nemotron-docgen modulo.py",
    tests: 1,
  },
  {
    id: "mock",
    title: "Nemotron Mock",
    category: "vibe",
    desc: "Servidor HTTP mock: graba peticiones y replaya respuestas para desarrollo offline.",
    features: ["Record/Replay", "HTTP", "SQLite", "Threading"],
    cli: "nemotron-mock --port 8080",
    tests: 1,
  },
  {
    id: "live",
    title: "Nemotron Live",
    category: "vibe",
    desc: "Observador de archivos con live-reload: ejecuta un comando al detectar cambios.",
    features: ["Watch", "Debounce", "Comando", "CLI"],
    cli: "nemotron-live ./src \"pytest\"",
    tests: 1,
  },
  {
    id: "share",
    title: "Nemotron Share",
    category: "benefit",
    desc: "Tokens de descarga única con expiración para compartir archivos localmente.",
    features: ["Tokens", "Expiración", "Unica descarga", "SQLite"],
    cli: "nemotron-share shares.db create file",
    tests: 1,
  },
  {
    id: "check",
    title: "Nemotron Check",
    category: "benefit",
    desc: "Comprobador de salud: HTTP, puertos TCP, expiración SSL.",
    features: ["HTTP", "TCP", "SSL", "CLI"],
    cli: "nemotron-check --http https://example.com",
    tests: 1,
  },
  {
    id: "convert",
    title: "Nemotron Convert",
    category: "vibe",
    desc: "Convertidor de archivos: CSV↔JSON, Markdown↔HTML, casos de texto.",
    features: ["CSV/JSON", "MD/HTML", "Case", "CLI"],
    cli: "nemotron-convert case Hola snake",
    tests: 3,
  },
  {
    id: "clean",
    title: "Nemotron Clean",
    category: "util",
    desc: "Limpiador de disco: temporales, duplicados, carpetas vacías, archivos antiguos.",
    features: ["Temp", "Duplicados", "Vacías", "Antiguos"],
    cli: "nemotron-clean ~/Downloads --older 30",
    tests: 1,
  },
  {
    id: "monitor",
    title: "Nemotron Monitor",
    category: "util",
    desc: "Monitor de procesos: vigila un comando, reinicia al fallar, registra tiempo.",
    features: ["Watch", "Auto-reinicio", "Uptime", "CLI"],
    cli: "nemotron-monitor \"python server.py\"",
    tests: 1,
  },
  {
    id: "teach",
    title: "Nemotron Teach",
    category: "teach",
    desc: "Enseñanza abierta: lecciones, cuestionarios y progreso en JSON.",
    features: ["Lecciones", "Quiz", "Progreso", "JSON"],
    cli: "nemotron-teach prog.json leccion",
    tests: 1,
  },
  {
    id: "code",
    title: "Nemotron Code",
    category: "teach",
    desc: "Aprender Python: micro-lecciones interactivas con ejecutor y comprobaciones.",
    features: ["Micro-lecciones", "Executor", "Checks", "CLI"],
    cli: "nemotron-code hola --code",
    tests: 2,
  },
  {
    id: "lang",
    title: "Nemotron Lang",
    category: "teach",
    desc: "Tarjetas de vocabulario con repetición espaciada y mazos JSON.",
    features: ["Flashcards", "Espaciada", "JSON", "CLI"],
    cli: "nemotron-lang ingles.json add",
    tests: 1,
  },
  {
    id: "math",
    title: "Nemotron Math",
    category: "teach",
    desc: "Tutor matemático: fracciones, conversiones y primos.",
    features: ["Fracciones", "Unidades", "Primos", "CLI"],
    cli: "nemotron-math --frac-add 1/2 1/3",
    tests: 3,
  },
  {
    id: "tramites",
    title: "Nemotron Tramites",
    category: "mig",
    desc: "Trámites para inmigrantes: requisitos, estados y documentos.",
    features: ["Requisitos", "Estados", "JSON", "CLI"],
    cli: "nemotron-tramites tramite.json add",
    tests: 1,
  },
  {
    id: "diccionario",
    title: "Nemotron Diccionario",
    category: "mig",
    desc: "Diccionario multilingüe: palabras, traducciones y ejemplos.",
    features: ["Multilingüe", "Ejemplos", "JSON", "CLI"],
    cli: "nemotron-diccionario dic.json add",
    tests: 1,
  },
  {
    id: "asilo",
    title: "Nemotron Asilo",
    category: "mig",
    desc: "Proceso de asilo: pasos, formularios, plazos y contactos de apoyo.",
    features: ["Pasos", "Plazos", "Hecho", "JSON"],
    cli: "nemotron-asilo asilo.json add",
    tests: 1,
  },
  {
    id: "vecino",
    title: "Nemotron Vecino",
    category: "mig",
    desc: "Red de vecinos inmigrantes: avisos, intercambios y ayuda mutua.",
    features: ["Avisos", "Intercambio", "Ayuda mutua", "JSON"],
    cli: "nemotron-vecino vecino.json publicar",
    tests: 1,
  },
  {
    id: "safe",
    title: "Nemotron Safe",
    category: "lgbt",
    desc: "Red segura LGBT+: lugares seguros, contactos de emergencia y alertas.",
    features: ["Lugares", "Contactos", "JSON", "CLI"],
    cli: "nemotron-safe red.json lugar",
    tests: 1,
  },
  {
    id: "pride",
    title: "Nemotron Pride",
    category: "lgbt",
    desc: "Orgullo LGBT+: historia, fechas, banderas y significados.",
    features: ["Banderas", "Fechas", "Notas", "JSON"],
    cli: "nemotron-pride org.json bandera",
    tests: 1,
  },
  {
    id: "salud",
    title: "Nemotron Salud",
    category: "lgbt",
    desc: "Salud LGBT+: guías, historiales médicos y recursos afirmativos.",
    features: ["Guías", "Historial", "Registro", "JSON"],
    cli: "nemotron-salud salud.json guia",
    tests: 1,
  },
  {
    id: "derechos",
    title: "Nemotron Derechos",
    category: "lgbt",
    desc: "Derechos LGBT+: leyes, protecciones, denuncias y recursos legales.",
    features: ["Leyes", "Paises", "Denuncias", "JSON"],
    cli: "nemotron-derechos derechos.json ley",
    tests: 1,
  },
  {
    id: "timer",
    title: "Nemotron Timer",
    category: "util",
    desc: "Temporizador y cronómetro de consola: cuenta regresiva y alarmas.",
    features: ["Cuenta regresiva", "Cronómetro", "Consola", "CLI"],
    cli: "nemotron-timer 60",
    tests: 1,
  },
];

function getCategoryLabel(cat) {
  const keys = {
    util: "catUtil",
    vibe: "catVibe",
    benefit: "catBenefit",
    teach: "catTeach",
    mig: "catMig",
    lgbt: "catLgbt",
  };
  return keys[cat] ? i18n.t(keys[cat]) : cat;
}

const CATEGORY_LABELS = {
  util: "Útil para ti",
  vibe: "Vibe coding",
  benefit: "Beneficiosas",
  teach: "Enseñanza abierta",
  mig: "Inmigrantes",
  lgbt: "LGBT",
};

const components = {
  render(containerId = "tools-container", filterCategory = "all", search = "") {
    const container = document.getElementById(containerId);
    if (!container) return;
    container.innerHTML = "";

    const filtered = TOOLS.filter((t) => {
      const matchCat = filterCategory === "all" || t.category === filterCategory;
      const matchSearch =
        t.title.toLowerCase().includes(search.toLowerCase()) ||
        t.desc.toLowerCase().includes(search.toLowerCase());
      return matchCat && matchSearch;
    });

    if (filtered.length === 0) {
      document.getElementById("empty-state").hidden = false;
      return;
    }
    document.getElementById("empty-state").hidden = true;

    filtered.forEach((tool) => {
      const card = document.createElement("article");
      card.className = "tool-card";
      card.dataset.id = tool.id;
      card.setAttribute("role", "button");
      card.setAttribute("tabindex", "0");
      card.setAttribute("aria-label", `Abrir detalle de ${tool.title}`);
      card.innerHTML = `
        <div class="tool-card-header">
          <div class="tool-icon"><i class="fa-solid ${this.iconFor(tool.id)}"></i></div>
          <h3>${tool.title}</h3>
        </div>
        <p>${tool.desc}</p>
        <div class="tool-card-meta">
          <span class="tool-category ${tool.category}">${getCategoryLabel(tool.category)}</span>
          <span class="text-xs text-muted">${tool.tests} test${tool.tests !== 1 ? "s" : ""}</span>
        </div>
        <div class="tool-actions">
          <button type="button" class="btn btn-sm btn-outline btn-full detail-btn" data-id="${tool.id}">${i18n.t("toolViewTests")}</button>
          <button type="button" class="btn btn-sm btn-primary btn-full cli-btn" data-id="${tool.id}">${i18n.t("toolOpenCli")}</button>
        </div>
      `;
      container.appendChild(card);

      const detailBtn = card.querySelector(".detail-btn");
      const cliBtn = card.querySelector(".cli-btn");
      if (detailBtn) {
        detailBtn.addEventListener("click", (e) => {
          e.stopPropagation();
          this.openDetail(tool);
        });
      }
      if (cliBtn) {
        cliBtn.addEventListener("click", (e) => {
          e.stopPropagation();
          if (navigator.clipboard) {
            navigator.clipboard.writeText(tool.cli).then(() => {
              const orig = cliBtn.textContent;
              cliBtn.textContent = i18n.t("toastCopied");
              setTimeout(() => { cliBtn.textContent = orig; }, 1400);
              a11y.announce(i18n.t("toastCopied"));
            });
          }
        });
      }

      card.addEventListener("click", (e) => {
        if (e.target.closest(".detail-btn") || e.target.closest(".cli-btn")) return;
        this.openDetail(tool);
      });
      card.addEventListener("keydown", (e) => {
        if (e.key === "Enter" || e.key === " ") {
          e.preventDefault();
          this.openDetail(tool);
        }
      });
    });
  },

  iconFor(id) {
    const map = {
      sync: "fa-arrows-rotate",
      audit: "fa-shield-halved",
      site: "fa-code",
      vault: "fa-lock",
      backup: "fa-database",
      notes: "fa-sticky-note",
      tui: "fa-terminal",
      gen: "fa-layer-group",
      refactor: "fa-wand-magic-sparkles",
      docgen: "fa-file-lines",
      mock: "fa-server",
      live: "fa-eye",
      share: "fa-share-nodes",
      check: "fa-circle-check",
      convert: "fa-exchange-alt",
      clean: "fa-broom",
      monitor: "fa-heart-pulse",
      teach: "fa-chalkboard-user",
      code: "fa-laptop-code",
      lang: "fa-comment-dots",
      math: "fa-calculator",
      tramites: "fa-file-import",
      diccionario: "fa-book",
      asilo: "fa-hands-holding-circle",
      vecino: "fa-users",
      safe: "fa-shield",
      pride: "fa-rainbow",
      salud: "fa-heart",
      derechos: "fa-balance-scale",
      timer: "fa-clock",
    };
    return map[id] || "fa-toolbox";
  },

  openDetail(tool) {
    storage.addRecent(tool.id);
    const panel = document.getElementById("tool-detail");
    const backdrop = document.getElementById("panel-backdrop");
    const title = document.getElementById("tool-detail-title");
    const badges = document.getElementById("panel-badges");
    const desc = document.getElementById("panel-description");
    const meta = document.getElementById("panel-meta");
    const features = document.getElementById("panel-features");
    const actions = document.getElementById("panel-actions");

    title.textContent = tool.title;
    badges.innerHTML = `
      <span class="badge badge-primary">${tool.category}</span>
      <span class="badge badge-success">${tool.tests} test${tool.tests !== 1 ? "s" : ""}</span>
    `;
    desc.textContent = tool.desc;
    meta.innerHTML = `
      <div class="meta-item"><span class="meta-label">Categoría</span><span class="meta-value">${CATEGORY_LABELS[tool.category] || tool.category}</span></div>
      <div class="meta-item"><span class="meta-label">CLI</span><span class="meta-value">${tool.cli}</span></div>
      <div class="meta-item"><span class="meta-label">Tests</span><span class="meta-value">${tool.tests}</span></div>
    `;
    features.innerHTML = tool.features
      .map((f) => `<div class="feature-item"><i class="fa-solid fa-check"></i>${f}</div>`)
      .join("");
    actions.innerHTML = `
      <button class="btn btn-primary btn-full" onclick="navigator.clipboard.writeText('${tool.cli}')"><i class="fa-solid fa-copy"></i> Copiar CLI</button>
      <button class="btn btn-outline btn-full" onclick="components.renderSource('${tool.id}')"><i class="fa-solid fa-code"></i> Código fuente</button>
    `;

    panel.classList.remove("hidden");
    backdrop.classList.remove("hidden");
    document.body.style.overflow = "hidden";
    a11y.announce(`Detalle de ${tool.title} abierto`);
  },

  closeDetail() {
    const panel = document.getElementById("tool-detail");
    const backdrop = document.getElementById("panel-backdrop");
    panel.classList.add("hidden");
    backdrop.classList.add("hidden");
    document.body.style.overflow = "";
  },

  renderSource(id) {
    const tool = TOOLS.find((t) => t.id === id);
    if (!tool) return;
    window.location.href = `../nemotron-${tool.id}/index.html`;
  },
};
