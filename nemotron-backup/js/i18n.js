/* ========================================
   Nemotron Backup — i18n (ES / EN / PT)
   ======================================== */

const i18n = {
  locales: { es: "Español", en: "English", pt: "Português" },
  current: "es",
  data: {
    es: {
      appName: "Nemotron Backup",
      tagline: "Backup incremental con deduplicación por contenido, índice SQLite y verificación de checksums.",
      navHome: "Inicio",
      navCli: "CLI",
      navFeatures: "Características",
      navTests: "Tests",
      navDashboard: "Panel",
      themeToggle: "Cambiar tema",
      langToggle: "Cambiar idioma",
      copyCli: "Copiar comando CLI",
      copySuccess: "Comando copiado al portapapeles",
      testsLabel: "Tests",
      categoryLabel: "Categoría",
      cliLabel: "Comando CLI",
      examplesLabel: "Ejemplos",
      footerDesc: "Herramientas de productividad, seguridad y publicación estática.",
      footerDocs: "Documentación",
      footerTests: "Tests",
      footerCli: "CLI",
      footerCopy: "© 2026 Nemotron. Código abierto.",
      catUtil: "Útil para ti",
      catVibe: "Vibe coding",
      catBenefit: "Beneficiosas",
      catTeach: "Enseñanza abierta",
      catMig: "Inmigrantes",
      catLgbt: "LGBT",
    },
    en: {
      appName: "Nemotron Backup",
      tagline: "Backup incremental con deduplicación por contenido, índice SQLite y verificación de checksums.",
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
      footerCopy: "© 2026 Nemotron. Open source.",
      catUtil: "Useful for you",
      catVibe: "Vibe coding",
      catBenefit: "Beneficial",
      catTeach: "Open teaching",
      catMig: "Immigrants",
      catLgbt: "LGBT",
    },
    pt: {
      appName: "Nemotron Backup",
      tagline: "Backup incremental con deduplicación por contenido, índice SQLite y verificación de checksums.",
      navHome: "Início",
      navCli: "CLI",
      navFeatures: "Recursos",
      navTests: "Testes",
      navDashboard: "Painel",
      themeToggle: "Alternar tema",
      langToggle: "Mudar idioma",
      copyCli: "Copiar comando CLI",
      copySuccess: "Comando copiado para a área de transferência",
      testsLabel: "Testes",
      categoryLabel: "Categoria",
      cliLabel: "Comando CLI",
      examplesLabel: "Exemplos",
      footerDesc: "Ferramentas de produtividade, segurança e publicação estática.",
      footerDocs: "Documentação",
      footerTests: "Testes",
      footerCli: "CLI",
      footerCopy: "© 2026 Nemotron. Código aberto.",
      catUtil: "Útil para você",
      catVibe: "Vibe coding",
      catBenefit: "Benéficas",
      catTeach: "Ensino aberto",
      catMig: "Imigrantes",
      catLgbt: "LGBT",
    },
  },

  t(key) {
    const ns = this.data[this.current];
    return ns && ns[key] ? ns[key] : key;
  },

  set(locale) {
    if (this.data[locale]) {
      this.current = locale;
      document.documentElement.lang = locale;
      this.apply();
    }
  },

  apply() {
    document.querySelectorAll("[data-i18n]").forEach((el) => {
      const key = el.getAttribute("data-i18n");
      const val = this.t(key);
      if (el.tagName === "INPUT" && el.type === "search") {
        el.placeholder = val;
      } else {
        el.innerHTML = val;
      }
    });
    const langBtn = document.querySelector(".lang-toggle");
    if (langBtn) langBtn.textContent = this.current.toUpperCase();
  },
};
