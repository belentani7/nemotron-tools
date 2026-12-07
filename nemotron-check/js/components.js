/* ========================================
   Nemotron Check — components
   ======================================== */

const components = {
  init() {
    this.bindCopy();
    this.bindLang();
    this.updateStats();
  },

  bindCopy() {
    const btn = document.getElementById("btn-copy-cli");
    const btnInline = document.getElementById("btn-copy-cli-inline");
    const btnMain = document.getElementById("btn-copy-cli-main");
    const btnOpenTests = document.getElementById("btn-open-tests");
    const testsSec = document.getElementById("tests");
    const code = `nemotron-check --http https://example.com`;

    const doCopy = () => {
      if (!navigator.clipboard) return;
      navigator.clipboard.writeText(code).then(() => {
        const t = btn || btnInline || btnMain;
        const orig = t ? t.textContent : "";
        if (t) t.textContent = i18n.t("copySuccess");
        setTimeout(() => { if (t) t.textContent = orig; }, 1500);
        a11y.announce(i18n.t("copySuccess"));
      });
    };

    if (btn) btn.addEventListener("click", doCopy);
    if (btnInline) btnInline.addEventListener("click", doCopy);
    if (btnMain) btnMain.addEventListener("click", doCopy);
    if (btnOpenTests && testsSec) btnOpenTests.addEventListener("click", () => testsSec.scrollIntoView({ behavior: "smooth" }));
  },

  bindLang() {
    const btn = document.querySelector(".lang-toggle");
    if (!btn) return;
    const langs = ["es", "en", "pt"];
    let idx = Math.max(0, langs.indexOf(storage.getLang()));
    btn.addEventListener("click", () => {
      idx = (idx + 1) % langs.length;
      storage.setLang(langs[idx]);
      this.updateStats();
    });
  },

  updateStats() {
    const catEl = document.querySelector(".tool-category-badge");
    if (catEl) catEl.textContent = i18n.t("catBenefit");
  },
};
