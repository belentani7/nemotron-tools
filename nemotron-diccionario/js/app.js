/* ========================================
   Nemotron Diccionario — app
   ======================================== */

const app = {
  init() {
    storage.loadPrefs();
    a11y.init();
    components.init();

    this.bindTheme();
    this.bindDetailClose();

    components.updateStats();

    setTimeout(() => {
      a11y.announce(i18n.t("appName") + " cargado.");
    }, 400);
  },

  bindTheme() {
    const btn = document.querySelector(".theme-toggle");
    if (!btn) return;
    btn.addEventListener("click", () => storage.toggleTheme());
  },

  bindDetailClose() {
    const close = document.querySelector(".panel-close");
    const backdrop = document.getElementById("panel-backdrop");
    if (close) close.addEventListener("click", () => {
      document.getElementById("tool-detail").classList.add("hidden");
      document.getElementById("panel-backdrop").classList.add("hidden");
      document.body.style.overflow = "";
    });
    if (backdrop) backdrop.addEventListener("click", () => {
      document.getElementById("tool-detail").classList.add("hidden");
      document.getElementById("panel-backdrop").classList.add("hidden");
      document.body.style.overflow = "";
    });
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape") {
        document.getElementById("tool-detail").classList.add("hidden");
        document.getElementById("panel-backdrop").classList.add("hidden");
        document.body.style.overflow = "";
      }
    });
  },
};

document.addEventListener("DOMContentLoaded", () => app.init());
