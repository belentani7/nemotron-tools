/* ========================================
   nemotron-dashboard — charts
   Gráficos con Canvas API (sin librerías externas)
   ======================================== */

const charts = {
  resolveColor(val, fallback) {
    if (!val) return fallback;
    if (val.startsWith("var(")) {
      const prop = val.slice(4, -1).trim();
      const resolved = getComputedStyle(document.documentElement).getPropertyValue(prop).trim();
      return resolved || fallback;
    }
    if (val.startsWith("--")) {
      const resolved = getComputedStyle(document.documentElement).getPropertyValue(val).trim();
      return resolved || fallback;
    }
    return val;
  },

  drawBar(canvasId, data, options = {}) {
    const canvas = document.getElementById(canvasId);
    if (!canvas) return;
    const ctx = canvas.getContext("2d");
    const dpr = window.devicePixelRatio || 1;
    const width = canvas.parentElement.clientWidth || 400;
    const height = canvas.parentElement.clientHeight || 200;
    canvas.width = width * dpr;
    canvas.height = height * dpr;
    ctx.scale(dpr, dpr);

    const {
      barColor = "--color-primary",
      barBg = "--color-border",
      labelColor = "--color-text-muted",
      maxHeight = 140,
    } = options;
    const resolvedBar = this.resolveColor(barColor, "#2563eb");
    const resolvedBg = this.resolveColor(barBg, "#e2e8f0");
    const resolvedLabel = this.resolveColor(labelColor, "#64748b");
    const resolvedText = this.resolveColor("--color-text-primary", "#0f172a");

    const maxVal = Math.max(...data.map((d) => d.value), 1);
    const barWidth = Math.max(24, Math.min(44, Math.floor((width - 80) / Math.max(data.length, 1)) - 16));
    const gap = Math.max(12, Math.min(24, Math.floor((width - 80 - barWidth * data.length) / Math.max(data.length, 1))));
    const startX = 44;

    ctx.clearRect(0, 0, width, height);

    ctx.strokeStyle = resolvedBg;
    ctx.lineWidth = 1;
    ctx.beginPath();
    ctx.moveTo(36, height - 30);
    ctx.lineTo(width - 16, height - 30);
    ctx.stroke();

    data.forEach((item, i) => {
      const x = startX + i * (barWidth + gap);
      const barH = (item.value / maxVal) * maxHeight;
      const y = height - 30 - barH;

      ctx.fillStyle = resolvedBg;
      ctx.fillRect(x, height - 30 - maxHeight, barWidth, maxHeight);

      ctx.fillStyle = resolvedBar;
      ctx.fillRect(x, y, barWidth, barH);

      ctx.fillStyle = resolvedText;
      ctx.font = "600 11px system-ui";
      ctx.textAlign = "center";
      ctx.fillText(String(item.value), x + barWidth / 2, y - 8);

      ctx.fillStyle = resolvedLabel;
      ctx.font = "400 11px system-ui";
      ctx.fillText(String(item.label).slice(0, 12), x + barWidth / 2, height - 12);
    });
  },

  drawDonut(canvasId, segments) {
    const canvas = document.getElementById(canvasId);
    if (!canvas) return;
    const ctx = canvas.getContext("2d");
    const dpr = window.devicePixelRatio || 1;
    const width = canvas.parentElement.clientWidth || 240;
    const height = canvas.parentElement.clientHeight || 200;
    const size = Math.min(width, height);
    canvas.width = width * dpr;
    canvas.height = height * dpr;
    ctx.scale(dpr, dpr);

    const cx = width / 2;
    const cy = height / 2;
    const radius = Math.max(40, size / 2 - 20);
    const total = Math.max(segments.reduce((s, seg) => s + seg.value, 0), 1);
    let startAngle = -Math.PI / 2;

    const palette = [
      this.resolveColor("--color-primary", "#2563eb"),
      this.resolveColor("--color-success", "#16a34a"),
      this.resolveColor("--color-warning", "#d97706"),
      this.resolveColor("--color-error", "#dc2626"),
      this.resolveColor("--color-info", "#0891b2"),
      "#7c3aed",
    ];

    ctx.clearRect(0, 0, width, height);

    segments.forEach((seg, i) => {
      const sliceAngle = (seg.value / total) * 2 * Math.PI;
      ctx.beginPath();
      ctx.moveTo(cx, cy);
      ctx.arc(cx, cy, radius, startAngle, startAngle + sliceAngle);
      ctx.closePath();
      ctx.fillStyle = palette[i % palette.length];
      ctx.fill();
      startAngle += sliceAngle;
    });

    ctx.fillStyle = this.resolveColor("--color-bg", "#ffffff");
    ctx.beginPath();
    ctx.arc(cx, cy, radius * 0.55, 0, 2 * Math.PI);
    ctx.fill();

    ctx.fillStyle = this.resolveColor("--color-text-primary", "#0f172a");
    ctx.font = "700 16px system-ui";
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText(String(segments.length), cx, cy - 4);
    ctx.font = "400 11px system-ui";
    ctx.fillText("categorías", cx, cy + 12);
  },
};
