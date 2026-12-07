"""Report formatting: JSON and HTML with severity coloring."""

from __future__ import annotations

import html
import json
from pathlib import Path

SEVERITY_ORDER = {"critical": 0, "high": 1, "medium": 2, "low": 3}


def sort_findings(findings: list[dict]) -> list[dict]:
    return sorted(
        findings,
        key=lambda f: (
            SEVERITY_ORDER.get(f["severity"], 9),
            f["file"],
            f["line"],
            f["rule_id"],
        ),
    )


def _summary(findings: list[dict]) -> dict:
    return {
        "total": len(findings),
        "critical": sum(1 for f in findings if f["severity"] == "critical"),
        "high": sum(1 for f in findings if f["severity"] == "high"),
        "medium": sum(1 for f in findings if f["severity"] == "medium"),
        "low": sum(1 for f in findings if f["severity"] == "low"),
    }


def write_json(findings: list[dict], output: Path) -> None:
    payload = {
        "summary": _summary(findings),
        "findings": sort_findings(findings),
    }
    output.write_text(json.dumps(payload, indent=2), encoding="utf-8")


def write_html(findings: list[dict], output: Path) -> None:
    findings = sort_findings(findings)
    counts = {sev: sum(1 for f in findings if f["severity"] == sev) for sev in ("critical", "high", "medium", "low")}
    rows = ""
    for f in findings:
        rows += (
            "<tr>"
            f"<td class='sev {html.escape(f['severity'])}'>{html.escape(f['severity'])}</td>"
            f"<td>{html.escape(f['rule_id'])}</td>"
            f"<td>{html.escape(f.get('category', ''))}</td>"
            f"<td>{html.escape(f['description'])}</td>"
            f"<td>{html.escape(f['file'])}</td>"
            f"<td>{f['line']}</td>"
            f"<td>{html.escape(f['match'])}</td>"
            f"<td>{f.get('entropy', 0)}</td>"
            "</tr>"
        )
    html_doc = f"""<!DOCTYPE html>
<html lang="en">
<meta charset="utf-8">
<title>nemotron-audit report</title>
<style>
body{{font-family:system-ui,-apple-system,Segoe UI,sans-serif;padding:24px;line-height:1.45}}
h1{{margin:0 0 8px;font-size:1.5rem}}
.summary{{display:flex;gap:16px;margin-bottom:24px}}
.badge{{display:inline-block;padding:2px 8px;border-radius:10px;font-size:0.75rem;font-weight:700;color:#fff}}
.badge.critical{{background:#b91c1c}}.badge.high{{background:#dc2626}}.badge.medium{{background:#d97706}}.badge.low{{background:#64748b}}
table{{width:100%;border-collapse:collapse}}
th,td{{text-align:left;padding:6px 8px;border-bottom:1px solid #e5e7eb;vertical-align:top}}
th{{font-size:0.7rem;text-transform:uppercase;letter-spacing:0.05em;color:#6b7280}}
tr:hover{{background:#f9fafb}}
.mono{{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:0.8rem;color:#374151}}
</style>
<h1>nemotron-audit report</h1>
<div class="summary">
  <span class="badge critical">critical {counts['critical']}</span>
  <span class="badge high">high {counts['high']}</span>
  <span class="badge medium">medium {counts['medium']}</span>
  <span class="badge low">low {counts['low']}</span>
  <span class="badge" style="background:#111827">total {len(findings)}</span>
</div>
<table>
<thead><tr><th>severity</th><th>rule</th><th>category</th><th>description</th><th>file</th><th>line</th><th>match</th><th>entropy</th></tr></thead>
<tbody>{rows}</tbody>
</table>
</html>"""
    output.write_text(html_doc, encoding="utf-8")


__all__ = ["sort_findings", "write_json", "write_html"]
