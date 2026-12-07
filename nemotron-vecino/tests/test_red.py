import sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from nemotron_vecino.red import RedVecinos


def test_publicar_listar(tmp_path):
    db = tmp_path / "v.json"
    r = RedVecinos(db)
    r.publicar("Ana", "alojamiento", "Habita disponible")
    avisos = r.list()
    assert len(avisos) == 1
    assert avisos[0]["texto"] == "Habita disponible"
    print("VECINO TESTS PASSED")


if __name__ == "__main__":
    import tempfile
    test_publicar_listar(Path(tempfile.mkdtemp()))
