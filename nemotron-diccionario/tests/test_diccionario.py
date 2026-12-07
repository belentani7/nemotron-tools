import sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from nemotron_diccionario.diccionario import Diccionario


def test_add_buscar(tmp_path):
    db = tmp_path / "dic.json"
    d = Diccionario(db)
    d.add("perro", "dog")
    e = d.buscar("perro")
    assert e["traduccion"] == "dog"
    assert d.buscar("gato") is None
    print("DICCIONARIO TESTS PASSED")


if __name__ == "__main__":
    import tempfile
    test_add_buscar(Path(tempfile.mkdtemp()))
