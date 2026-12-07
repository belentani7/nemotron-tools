/* ========================================
   nemotron-dashboard — storage
   Almacenamiento local y preferencias (tema, idioma)
   ======================================== */

const storage = {
  KEY_THEME: "nemotron-theme",
  KEY_LANG: "nemotron-lang",

  getTheme() {
    try {
      const v = localStorage.getItem(this.KEY_THEME);
      if (v === "dark" || v === "light") return v;
    } catch (e) {}
    return window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
  },

  setTheme(theme) {
    try {
      localStorage.setItem(this.KEY_THEME, theme);
    } catch (e) {}
    document.documentElement.setAttribute("data-theme", theme);
    const btn = document.querySelector(".theme-toggle");
    if (btn) {
      const pressed = theme === "dark";
      btn.setAttribute("aria-pressed", String(pressed));
      const moon = btn.querySelector(".fa-moon");
      const sun = btn.querySelector(".fa-sun");
      if (moon) moon.style.display = pressed ? "none" : "inline";
      if (sun) sun.style.display = pressed ? "inline" : "none";
    }
  },

  toggleTheme() {
    const current = document.documentElement.getAttribute("data-theme") || this.getTheme();
    const next = current === "dark" ? "light" : "dark";
    this.setTheme(next);
    a11y.announce(`Tema cambiado a ${next === "dark" ? "oscuro" : "claro"}`);
  },

  getLang() {
    try {
      const v = localStorage.getItem(this.KEY_LANG);
      if (v && i18n.data[v]) return v;
    } catch (e) {}
    return "es";
  },

  setLang(lang) {
    try {
      localStorage.setItem(this.KEY_LANG, lang);
    } catch (e) {}
    i18n.set(lang);
  },

  loadPrefs() {
    this.setTheme(this.getTheme());
    i18n.set(this.getLang());
  },

  /* Guardar/cargar estado de herramientas recientemente usadas */
  getRecent() {
    try {
      return JSON.parse(localStorage.getItem("nemotron-recent") || "[]");
    } catch (e) {
      return [];
    }
  },

  addRecent(toolId) {
    try {
      const recent = this.getRecent().filter((id) => id !== toolId);
      recent.unshift(toolId);
      localStorage.setItem("nemotron-recent", JSON.stringify(recent.slice(0, 5)));
    } catch (e) {}
  },
};
