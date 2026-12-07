import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from nemotron_pride.pride import Orgullo


def test_bandera_fecha(tmp_path):
    db = tmp_path / "p.json"
    o = Orgullo(db)
    assert o.bandera("Trans") == ["azul claro", "rosa", "blanco", "rosa", "azul claro"]
    assert "Stonewall" in o.fecha("28 de junio")
    print("PRIDE TESTS PASSED")


if __name__ == "__main__":
    import tempfile
    test_bandera_fecha(Path(tempfile.mkdtemp()))
