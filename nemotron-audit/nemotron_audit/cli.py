"""Command-line interface for nemotron-audit."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .reporter import write_html, write_json
from .rules import SEVERITY_ORDER
from .scanner import _compiled_rules, scan_file, walk
from .dependencies import scan_package_json, scan_requirements_txt, scan_lockfile


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="nemotron-audit",
        description="Scan a repository for exposed secrets and credentials.",
    )
    parser.add_argument("path", type=Path, help="Directory to scan")
    parser.add_argument("--output", type=Path, help="Write report to this file (default: stdout JSON)")
    parser.add_argument("--format", choices=["json", "html"], default="json", help="Report format (default: json)")
    parser.add_argument("--fail-on", choices=["critical", "high", "medium", "low"], default="critical", help="Exit non-zero if any finding at or above this severity exists")
    parser.add_argument("--include-deps", action="store_true", help="Also scan dependency manifests (package.json, requirements.txt, lockfiles)")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    root = args.path
    if not root.is_dir():
        print(f"error: not a directory: {root}", file=sys.stderr)
        return 2

    compiled = _compiled_rules()
    findings: list[dict] = []
    for file_path in walk(root):
        findings.extend(scan_file(file_path, compiled))

    if args.include_deps:
        for file_path in root.rglob("*"):
            if not file_path.is_file():
                continue
            name = file_path.name
            if name == "package.json":
                findings.extend(scan_package_json(file_path))
            elif name == "requirements.txt":
                findings.extend(scan_requirements_txt(file_path))
            elif name in ("Pipfile.lock", "poetry.lock", "package-lock.json", "yarn.lock"):
                findings.extend(scan_lockfile(file_path))

    if args.format == "json":
        import json

        report = json.dumps(
            {
                "summary": {
                    "total": len(findings),
                    "critical": sum(1 for f in findings if f["severity"] == "critical"),
                    "high": sum(1 for f in findings if f["severity"] == "high"),
                    "medium": sum(1 for f in findings if f["severity"] == "medium"),
                    "low": sum(1 for f in findings if f["severity"] == "low"),
                },
                "findings": sorted(
                    findings,
                    key=lambda f: (
                        SEVERITY_ORDER.get(f["severity"], 9),
                        f["file"],
                        f["line"],
                        f["rule_id"],
                    ),
                ),
            },
            indent=2,
        )
        if args.output:
            args.output.write_text(report, encoding="utf-8")
        else:
            print(report)
    else:
        write_html(findings, args.output or Path("nemotron-audit-report.html"))

    threshold = SEVERITY_ORDER[args.fail_on]
    if any(SEVERITY_ORDER[f["severity"]] <= threshold for f in findings):
        print(f"audit failed: findings at or above {args.fail_on}", file=sys.stderr)
        return 1
    print(f"audit clean: {len(findings)} findings below {args.fail_on}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
