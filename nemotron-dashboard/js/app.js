/* ========================================
   nemotron-dashboard — app
   Lógica principal: routing, eventos, inicialización
   ======================================== */

const app = {
  init() {
    storage.loadPrefs();
    a11y.init();

    this.bindTheme();
    this.bindLang();
    this.bindSearch();
    this.bindFilters();
    this.bindHeroActions();
    this.bindDetailClose();
    this.bindReset();
    this.bindHeaderScroll();

    components.render("tools-container", "all", "");
    this.renderStats();
    this.drawCharts();

    setTimeout(() => {
      a11y.announce(i18n.t("appName") + " cargado. " + TOOLS.length + " herramientas disponibles.");
    }, 400);
  },

  bindTheme() {
    const btn = document.querySelector(".theme-toggle");
    if (!btn) return;
    btn.addEventListener("click", () => {
      storage.toggleTheme();
      this.drawCharts();
    });
  },

  bindLang() {
    const btn = document.querySelector(".lang-toggle");
    if (!btn) return;
    const langs = ["es", "en", "pt"];
    let idx = Math.max(0, langs.indexOf(storage.getLang()));
    btn.addEventListener("click", () => {
      idx = (idx + 1) % langs.length;
      storage.setLang(langs[idx]);
      const activeChip = document.querySelector(".chip-active");
      const category = activeChip ? activeChip.dataset.category : "all";
      const searchEl = document.getElementById("global-search");
      components.render("tools-container", category, searchEl ? searchEl.value : "");
      this.drawCharts();
    });
  },

  bindHeroActions() {
    const openTools = document.getElementById("btn-open-tools");
    const headerBtn = document.querySelector(".header-btn");
    const quickStatus = document.getElementById("btn-quick-status");
    const toolsSection = document.getElementById("tools-grid");
    const statsSection = document.querySelector(".stats-section");

    if (openTools && toolsSection) {
      openTools.addEventListener("click", () => toolsSection.scrollIntoView({ behavior: "smooth" }));
    }
    if (headerBtn && toolsSection) {
      headerBtn.addEventListener("click", () => toolsSection.scrollIntoView({ behavior: "smooth" }));
    }
    if (quickStatus && statsSection) {
      quickStatus.addEventListener("click", () => statsSection.scrollIntoView({ behavior: "smooth" }));
    }
  },

  bindSearch() {
    const input = document.getElementById("global-search");
    if (!input) return;
    let timer;
    input.addEventListener("input", (e) => {
      clearTimeout(timer);
      timer = setTimeout(() => {
        const chip = document.querySelector(".chip-active");
        components.render("tools-container", chip ? chip.dataset.category : "all", e.target.value);
        a11y.announce(`Búsqueda: ${e.target.value}`);
      }, 150);
    });
  },

  bindFilters() {
    document.querySelectorAll(".chip").forEach((chip) => {
      chip.addEventListener("click", () => {
        document.querySelectorAll(".chip").forEach((c) => c.classList.remove("chip-active"));
        chip.classList.add("chip-active");
        const searchEl = document.getElementById("global-search");
        components.render("tools-container", chip.dataset.category, searchEl ? searchEl.value : "");
        a11y.announce(`Filtro: ${chip.textContent}`);
      });
    });
  },

  bindDetailClose() {
    const close = document.querySelector(".panel-close");
    const backdrop = document.getElementById("panel-backdrop");
    if (close) close.addEventListener("click", () => components.closeDetail());
    if (backdrop) backdrop.addEventListener("click", () => components.closeDetail());
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape") components.closeDetail();
    });
  },

  bindReset() {
    const btn = document.getElementById("btn-reset-filters");
    if (!btn) return;
    btn.addEventListener("click", () => {
      document.querySelectorAll(".chip").forEach((c) => c.classList.remove("chip-active"));
      const allChip = document.querySelector('[data-category="all"]');
      if (allChip) allChip.classList.add("chip-active");
      const searchEl = document.getElementById("global-search");
      if (searchEl) searchEl.value = "";
      components.render("tools-container", "all", "");
    });
  },

  bindHeaderScroll() {
    const header = document.getElementById("site-header");
    if (!header) return;
    let last = window.scrollY;
    window.addEventListener("scroll", () => {
      const y = window.scrollY;
      if (y > 10 && y > last) header.style.transform = "translateY(-100%)";
      else header.style.transform = "translateY(0)";
      header.style.transition = "transform 0.2s ease";
      last = y;
    });
  },

  renderStats() {
    const totalTools = TOOLS.length;
    const totalModules = TOOLS.reduce((s) => s + 4, 0);
    const totalTests = TOOLS.reduce((s, t) => s + t.tests, 0);
    const el = (id, val) => {
      const e = document.getElementById(id);
      if (e) e.textContent = val;
    };
    el("stat-tools", totalTools);
    el("stat-modules", totalModules + "+");
    el("stat-tests", totalTests);
  },

  drawCharts() {
    const cats = {};
    TOOLS.forEach((t) => {
      cats[t.category] = (cats[t.category] || 0) + t.tests;
    });
    const barData = Object.entries(cats).map(([cat, val]) => ({
      label: getCategoryLabel(cat),
      value: val,
    }));
    charts.drawBar("chart-tests", barData);
    charts.drawDonut("chart-dist", barData);
  },
};

document.addEventListener("DOMContentLoaded", () => app.init());
