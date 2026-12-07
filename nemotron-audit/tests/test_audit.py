import sys, tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from nemotron_audit.scanner import scan_file, walk, shannon_entropy
from nemotron_audit.rules import _compiled_rules
from nemotron_audit.dependencies import scan_package_json, scan_requirements_txt, scan_lockfile


def _tmp():
    return Path(tempfile.mkdtemp())


def test_detects_aws_key():
    tmp = _tmp()
    p = tmp / "config.txt"
    p.write_text('AWS_KEY = AKIAIOSFODNN7EXAMPLE\n')
    compiled = _compiled_rules()
    findings = scan_file(p, compiled)
    assert any(f["rule_id"] == "aws-access-key" for f in findings)


def test_detects_private_key():
    tmp = _tmp()
    p = tmp / "key.pem"
    p.write_text("-----BEGIN RSA PRIVATE KEY-----\nMII...\n-----END RSA PRIVATE KEY-----\n")
    compiled = _compiled_rules()
    findings = scan_file(p, compiled)
    assert any(f["rule_id"] == "private-key" for f in findings)


def test_walk_skips_git():
    tmp = _tmp()
    (tmp / ".git").mkdir(exist_ok=True)
    (tmp / ".git" / "config").write_text("AKIAIOSFODNN7EXAMPLE\n")
    (tmp / "safe.txt").write_text("nothing\n")
    files = [f.relative_to(tmp) for f in walk(tmp)]
    assert Path("safe.txt") in files
    assert not any(str(f).startswith(".git") for f in files)


def test_entropy():
    tmp = _tmp()
    p = tmp / "ent.txt"
    p.write_text("AKIAIOSFODNN7EXAMPLEAKIAIOSFODNN7EXAMPLE\n")
    compiled = _compiled_rules()
    findings = scan_file(p, compiled)
    assert any(f["rule_id"] == "aws-access-key" for f in findings)
    assert findings[0]["entropy"] > 0


def test_package_json():
    tmp = _tmp()
    p = tmp / "package.json"
    p.write_text('{"dependencies": {"lodash": "4.17.21-token-secret"}}')
    findings = scan_package_json(p)
    assert any(f["rule_id"] == "suspicious-dependency-version" for f in findings)


def test_requirements_txt():
    tmp = _tmp()
    p = tmp / "requirements.txt"
    p.write_text("mi-paquete @ https://example.com/pkg#token-secret\n")
    findings = scan_requirements_txt(p)
    assert any(f["rule_id"] == "suspicious-requirement" for f in findings)


def test_lockfile():
    tmp = _tmp()
    p = tmp / "package-lock.json"
    p.write_text('"resolved": "https://registry.npmjs.org/x/-/_/x-abc123def456ghi789jkl012mno345pqr678stu901.tgz"')
    findings = scan_lockfile(p)
    assert any(f["rule_id"] == "high-entropy-lockfile-token" for f in findings)


if __name__ == "__main__":
    test_detects_aws_key()
    test_detects_private_key()
    test_walk_skips_git()
    test_entropy()
    test_package_json()
    test_requirements_txt()
    test_lockfile()
    print("AUDIT TESTS PASSED")
