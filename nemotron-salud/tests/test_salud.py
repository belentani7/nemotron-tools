import sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from nemotron_salud.salud import SaludLGBT


def test_guia_registro(tmp_path):
    db = tmp_path / "s.json"
    s = SaludLGBT(db)
    assert "afirmacion" in s.guia("trans").lower()
    s.add_registro("2026-12-06", "consulta", "control")
    assert len(s.list()) == 1
    print("SALUD TESTS PASSED")


if __name__ == "__main__":
    import tempfile
    test_guia_registro(Path(tempfile.mkdtemp()))
