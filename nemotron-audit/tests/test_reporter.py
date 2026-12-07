import json
import tempfile
from pathlib import Path

from nemotron_audit.reporter import write_json, write_html


def test_json_report_shape(tmp_path):
    findings = [
        {"rule_id": "aws-access-key", "severity": "critical", "description": "x", "file": "a.py", "line": 1, "match": "AKIA..."},
    ]
    out = tmp_path / "r.json"
    write_json(findings, out)
    data = json.loads(out.read_text())
    assert data["summary"]["total"] == 1
    assert data["summary"]["critical"] == 1
    assert len(data["findings"]) == 1


def test_html_report_writes(tmp_path):
    out = tmp_path / "r.html"
    write_html([], out)
    assert out.read_text().startswith("<!DOCTYPE html>")
