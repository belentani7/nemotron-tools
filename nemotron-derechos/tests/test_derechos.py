import sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from nemotron_derechos.derechos import DerechosLGBT


def test_ley_denuncia(tmp_path):
    db = tmp_path / "d.json"
    der = DerechosLGBT(db)
    assert "Matrimonio" in der.ley("MX")
    assert der.ley("ZZ") is None
    der.add_denuncia("2026-12-06", "Lugar", "Desc")
    assert len(der.list()) == 1
    print("DERECHOS TESTS PASSED")


if __name__ == "__main__":
    import tempfile
    test_ley_denuncia(Path(tempfile.mkdtemp()))
