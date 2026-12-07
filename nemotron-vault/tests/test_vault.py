import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from nemotron_vault.vault import Vault


def test_roundtrip(tmp_path):
    db = tmp_path / "vault.db"
    with Vault(db, "test-pass") as v:
        v.set_secret("vault_entry", "sovereign-demo-value-roundtrip")
        assert v.get_secret("vault_entry") == "sovereign-demo-value-roundtrip"
        assert v.list_secrets() == ["vault_entry"]
        assert v.remove_secret("vault_entry") is True
        assert v.get_secret("vault_entry") is None
        assert v.remove_secret("missing") is False
        assert v.list_secrets() == []


def test_isolation_different_passwords(tmp_path):
    db = tmp_path / "vault_b.db"
    with Vault(db, "pass-a") as va:
        va.set_secret("s", "value-a")
    with Vault(db, "pass-b") as vb:
        assert vb.get_secret("s") is None


if __name__ == "__main__":
    import tempfile

    with tempfile.TemporaryDirectory() as td:
        test_roundtrip(Path(td))
        test_isolation_different_passwords(Path(td))
    print("VAULT TESTS PASSED")
