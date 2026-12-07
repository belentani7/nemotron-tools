/* ========================================
   nemotron-dashboard — a11y
   Accesibilidad: foco, skip links, teclado, ARIA
   ======================================== */

const a11y = {
  init() {
    this.trapFocus();
    this.skipLinkFocus();
    this.menuKeyboard();
    this.announceRegion();
  },

  /* Foco visible mejorado para teclado */
  trapFocus() {
    document.addEventListener("keydown", (e) => {
      if (e.key === "Tab") {
        document.body.classList.add("keyboard-nav");
      }
      if (e.key === "Mouse" || e.pointerType) {
        document.body.classList.remove("keyboard-nav");
      }
    });
    document.addEventListener("mousedown", () => {
      document.body.classList.remove("keyboard-nav");
    });
  },

  /* El saltar al contenido recibe foco y mueve el foco al main */
  skipLinkFocus() {
    const skip = document.querySelector(".skip-link");
    const main = document.getElementById("main");
    if (!skip || !main) return;
    skip.addEventListener("click", (e) => {
      e.preventDefault();
      main.setAttribute("tabindex", "-1");
      main.focus();
      main.scrollIntoView({ behavior: "smooth" });
    });
  },

  /* Menú móvil: Enter/Esc para abrir/cerrar, flechas para navegar */
  menuKeyboard() {
    const toggle = document.querySelector(".nav-toggle");
    const nav = document.getElementById("nav-menu");
    if (!toggle || !nav) return;

    toggle.addEventListener("keydown", (e) => {
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        this.toggleMenu(toggle, nav);
      }
      if (e.key === "Escape") {
        this.closeMenu(toggle, nav);
      }
    });

    const links = nav.querySelectorAll(".nav-link");
    links.forEach((link, idx) => {
      link.addEventListener("keydown", (e) => {
        if (e.key === "ArrowDown") {
          e.preventDefault();
          const next = links[(idx + 1) % links.length];
          next.focus();
        }
        if (e.key === "ArrowUp") {
          e.preventDefault();
          const prev = links[(idx - 1 + links.length) % links.length];
          prev.focus();
        }
        if (e.key === "Escape") {
          this.closeMenu(toggle, nav);
          toggle.focus();
        }
      });
    });
  },

  toggleMenu(toggle, nav) {
    const open = nav.classList.toggle("open");
    toggle.setAttribute("aria-expanded", open);
    if (open) {
      const firstLink = nav.querySelector(".nav-link");
      if (firstLink) firstLink.focus();
    }
  },

  closeMenu(toggle, nav) {
    nav.classList.remove("open");
    toggle.setAttribute("aria-expanded", "false");
    toggle.focus();
  },

  /* Región de anuncios para lectores de pantalla */
  announceRegion() {
    const region = document.createElement("div");
    region.setAttribute("aria-live", "polite");
    region.setAttribute("aria-atomic", "true");
    region.className = "visually-hidden";
    region.id = "a11y-announcer";
    document.body.appendChild(region);
  },

  announce(message) {
    const region = document.getElementById("a11y-announcer");
    if (!region) return;
    region.textContent = "";
    setTimeout(() => {
      region.textContent = message;
    }, 50);
  },
};
